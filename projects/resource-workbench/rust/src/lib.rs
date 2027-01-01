use sha2::{Digest, Sha256};
use std::ops::Range;

pub const OBJECT_MAGIC: &[u8; 8] = b"JRWOBJ1\n";
pub const MAX_CHUNK_BYTES: usize = 64 * 1024 * 1024;
const GEAR_SEED: &[u8] = b"JRW-GEAR-CDC-v1";

fn gear_table() -> [u64; 256] {
    let mut table = [0u64; 256];
    for (index, slot) in table.iter_mut().enumerate() {
        let mut input = Vec::with_capacity(GEAR_SEED.len() + 1);
        input.extend_from_slice(GEAR_SEED);
        input.push(index as u8);
        let digest = Sha256::digest(&input);
        *slot = u64::from_be_bytes(
            digest[..8]
                .try_into()
                .expect("SHA-256 prefix is eight bytes"),
        );
    }
    table
}

/// Deterministic Gear CDC boundaries compatible with the Python reference implementation.
pub fn chunk_ranges(
    data: &[u8],
    min_size: usize,
    average_size: usize,
    max_size: usize,
) -> Result<Vec<Range<usize>>, String> {
    if min_size == 0
        || min_size > average_size
        || average_size > max_size
        || max_size > MAX_CHUNK_BYTES
    {
        return Err("invalid content-defined chunking bounds".to_string());
    }
    if data.is_empty() {
        return Ok(Vec::new());
    }
    let bit_length = usize::BITS - average_size.leading_zeros();
    let shift = bit_length.saturating_sub(1);
    let mask = (1u64 << shift) - 1;
    let gear = gear_table();
    let mut ranges = Vec::new();
    let mut start = 0usize;
    let mut rolling = 0u64;

    for (index, byte) in data.iter().enumerate() {
        rolling = rolling.wrapping_shl(1).wrapping_add(gear[*byte as usize]);
        let length = index + 1 - start;
        if length >= min_size && ((rolling & mask) == 0 || length >= max_size) {
            ranges.push(start..index + 1);
            start = index + 1;
            rolling = 0;
        }
    }
    if start < data.len() {
        ranges.push(start..data.len());
    }
    Ok(ranges)
}

pub fn sha256_hex(data: &[u8]) -> String {
    let digest = Sha256::digest(data);
    digest.iter().map(|byte| format!("{byte:02x}")).collect()
}

/// Encodes the same version-1 object envelope as the Python reference vault.
/// Uses Zstandard when it saves at least one percent; otherwise stores raw bytes.
pub fn encode_object(raw: &[u8], zstd_level: i32) -> Result<Vec<u8>, String> {
    if raw.len() > MAX_CHUNK_BYTES {
        return Err("raw chunk exceeds maximum supported size".to_string());
    }
    let compressed = zstd::bulk::compress(raw, zstd_level)
        .map_err(|error| format!("zstd compression failed: {error}"))?;
    let (codec, payload): (&[u8], &[u8]) = if compressed.len() * 100 <= raw.len() * 99 {
        (b"zstd", compressed.as_slice())
    } else {
        (b"raw", raw)
    };
    if raw.len() > u64::MAX as usize {
        return Err("raw chunk size cannot be represented".to_string());
    }
    let mut output = Vec::with_capacity(17 + codec.len() + payload.len());
    output.extend_from_slice(OBJECT_MAGIC);
    output.push(codec.len() as u8);
    output.extend_from_slice(&(raw.len() as u64).to_be_bytes());
    output.extend_from_slice(codec);
    output.extend_from_slice(payload);
    Ok(output)
}

/// Decodes a version-1 object and verifies the uncompressed SHA-256 digest.
pub fn decode_object(object: &[u8], expected_sha256: &str) -> Result<Vec<u8>, String> {
    if object.len() < 17 || &object[..8] != OBJECT_MAGIC {
        return Err("invalid or truncated object header".to_string());
    }
    let codec_len = object[8] as usize;
    let raw_size = u64::from_be_bytes(object[9..17].try_into().expect("header checked"));
    if codec_len == 0 || raw_size > MAX_CHUNK_BYTES as u64 {
        return Err("invalid object codec or raw size".to_string());
    }
    let payload_start = 17 + codec_len;
    if object.len() < payload_start {
        return Err("truncated object codec".to_string());
    }
    let codec = std::str::from_utf8(&object[17..payload_start])
        .map_err(|_| "object codec is not UTF-8".to_string())?;
    let payload = &object[payload_start..];
    let raw = match codec {
        "raw" => payload.to_vec(),
        "zstd" => zstd::bulk::decompress(payload, raw_size as usize)
            .map_err(|error| format!("zstd decompression failed: {error}"))?,
        _ => return Err(format!("unsupported object codec: {codec}")),
    };
    if raw.len() != raw_size as usize {
        return Err("decompressed object size mismatch".to_string());
    }
    if sha256_hex(&raw) != expected_sha256 {
        return Err("object SHA-256 mismatch".to_string());
    }
    Ok(raw)
}

#[cfg(test)]
mod tests {
    use super::*;

    fn xorshift_bytes(length: usize) -> Vec<u8> {
        let mut state: u32 = 0x1234_5678;
        let mut output = Vec::with_capacity(length);
        for _ in 0..length {
            state ^= state << 13;
            state ^= state >> 17;
            state ^= state << 5;
            output.push((state & 0xff) as u8);
        }
        output
    }

    #[test]
    fn chunk_boundaries_match_python_reference_golden_vector() {
        let data = xorshift_bytes(5_000_000);
        let ranges = chunk_ranges(&data, 256 * 1024, 1024 * 1024, 4 * 1024 * 1024).unwrap();
        let ends: Vec<usize> = ranges.iter().map(|range| range.end).collect();
        assert_eq!(ends, vec![573_964, 1_978_810, 4_896_081, 5_000_000]);
        let reconstructed: Vec<u8> = ranges
            .iter()
            .flat_map(|range| data[range.clone()].iter().copied())
            .collect();
        assert_eq!(reconstructed, data);
    }

    #[test]
    fn empty_input_has_no_chunks() {
        assert!(chunk_ranges(&[], 1, 2, 4).unwrap().is_empty());
    }

    #[test]
    fn invalid_chunk_bounds_are_rejected() {
        assert!(chunk_ranges(b"data", 10, 5, 20).is_err());
    }

    #[test]
    fn object_round_trip_verifies_hash_and_format() {
        let raw = b"JARYAN content vault repeatable data ".repeat(20_000);
        let encoded = encode_object(&raw, 3).unwrap();
        assert_eq!(&encoded[..8], OBJECT_MAGIC);
        assert_eq!(decode_object(&encoded, &sha256_hex(&raw)).unwrap(), raw);
    }

    #[test]
    fn object_hash_mismatch_is_rejected() {
        let encoded = encode_object(b"payload", 3).unwrap();
        assert!(decode_object(&encoded, &"0".repeat(64)).is_err());
    }

    #[test]
    fn oversized_chunks_are_rejected() {
        assert!(encode_object(&vec![0u8; MAX_CHUNK_BYTES + 1], 1).is_err());
    }
}
