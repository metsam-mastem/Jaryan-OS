from __future__ import annotations
import hashlib, tempfile, unittest
from pathlib import Path
from jaryan_resource_workbench.byte_exchange import ExchangeError, decode_file, encode_file

class ByteExchangeTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory(); self.root=Path(self.temp.name)
        self.source=self.root/"sample.bin"; self.payload=bytes(range(256))*37+b"JARYAN-FRACTAL-CODE\x00\xff"
        self.source.write_bytes(self.payload)
    def tearDown(self): self.temp.cleanup()
    def test_base64_round_trip(self):
        encoded=self.root/"sample.b64.txt"; restored=self.root/"restored.bin"
        meta=encode_file(self.source,encoded,"base64"); result=decode_file(encoded,restored,"base64",meta["sha256"])
        self.assertEqual(restored.read_bytes(),self.payload); self.assertEqual(result["sha256"],hashlib.sha256(self.payload).hexdigest())
        self.assertEqual(result["status"],"VERIFIED")
    def test_hex_round_trip(self):
        encoded=self.root/"sample.hex.txt"; restored=self.root/"restored-hex.bin"
        meta=encode_file(self.source,encoded,"hex"); result=decode_file(encoded,restored,"hex",meta["sha256"])
        self.assertEqual(restored.read_bytes(),self.payload); self.assertEqual(result["status"],"VERIFIED")
    def test_wrong_digest_removes_partial_output(self):
        encoded=self.root/"sample.b64.txt"; restored=self.root/"bad.bin"; encode_file(self.source,encoded,"base64")
        with self.assertRaises(ExchangeError): decode_file(encoded,restored,"base64","0"*64)
        self.assertFalse(restored.exists())
    def test_malformed_input_fails_closed(self):
        encoded=self.root/"bad.txt"; encoded.write_text("%%%not-base64%%%\n",encoding="ascii"); restored=self.root/"bad.bin"
        with self.assertRaises(ExchangeError): decode_file(encoded,restored,"base64")
        self.assertFalse(restored.exists())
    def test_existing_destination_is_not_overwritten(self):
        encoded=self.root/"exists.txt"; encoded.write_text("preserve",encoding="ascii")
        with self.assertRaises(ExchangeError): encode_file(self.source,encoded,"base64")
        self.assertEqual(encoded.read_text(encoding="ascii"),"preserve")

    def test_rejects_oversized_base64_line_without_partial_output(self):
        encoded=self.root/"oversized.b64.txt"; encoded.write_text("A"*1000000,encoding="ascii")
        restored=self.root/"oversized-restored.bin"
        with self.assertRaises(ExchangeError):
            decode_file(encoded,restored,"base64")
        self.assertFalse(restored.exists())

    def test_sidecar_is_not_overwritten(self):
        encoded=self.root/"occupied.txt"
        sidecar=Path(str(encoded)+".jfc.json")
        sidecar.write_text("keep",encoding="utf-8")
        with self.assertRaises(ExchangeError):
            encode_file(self.source,encoded,"base64")
        self.assertFalse(encoded.exists())
        self.assertEqual(sidecar.read_text(encoding="utf-8"),"keep")

    def test_invalid_expected_digest_rejected_before_output(self):
        encoded=self.root/"valid.txt"
        encode_file(self.source,encoded,"base64")
        restored=self.root/"bad-digest.bin"
        with self.assertRaises(ExchangeError):
            decode_file(encoded,restored,"base64","not-a-digest")
        self.assertFalse(restored.exists())

    def test_rejects_symlink_source(self):
        link=self.root/"source-link.bin"
        try:
            link.symlink_to(self.source)
        except (OSError,NotImplementedError):
            self.skipTest("symlinks are unavailable")
        with self.assertRaises((ExchangeError,OSError)):
            encode_file(link,self.root/"link-output.txt","base64")

    def test_rejects_oversized_hex_line_without_partial_output(self):
        encoded=self.root/"oversized.hex.txt"; encoded.write_text("A"*1000000,encoding="ascii")
        restored=self.root/"oversized-hex-restored.bin"
        with self.assertRaises(ExchangeError):
            decode_file(encoded,restored,"hex")
        self.assertFalse(restored.exists())

if __name__=="__main__": unittest.main()
