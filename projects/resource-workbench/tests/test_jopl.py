import unittest

from jaryan_resource_workbench.jopl import Packet, PacketError, decode_packet, encode_packet


class JoplPacketTests(unittest.TestCase):
    def setUp(self):
        self.packet = Packet("a" * 64, "b" * 32, 2, 8, b"JARYAN-FRACTAL-CODE", True)

    def test_packet_round_trip(self):
        self.assertEqual(decode_packet(encode_packet(self.packet)), self.packet)

    def test_rejects_truncated_packet(self):
        with self.assertRaises(PacketError):
            decode_packet(b"JOPL")

    def test_rejects_payload_tampering(self):
        encoded = bytearray(encode_packet(self.packet))
        encoded[-1] ^= 1
        with self.assertRaises(PacketError):
            decode_packet(bytes(encoded))

    def test_rejects_trailing_bytes(self):
        with self.assertRaises(PacketError):
            decode_packet(encode_packet(self.packet) + b"x")

    def test_rejects_invalid_shard_index(self):
        with self.assertRaises(PacketError):
            encode_packet(Packet("a" * 64, "b" * 32, 8, 8, b"x"))


if __name__ == "__main__":
    unittest.main()
