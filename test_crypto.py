import base64
import unittest
from crypto import CryptoManager

class CryptoTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.private, cls.public = CryptoManager.generate_key_pair()
        cls.password = "test-only-password"
        cls.pem = CryptoManager.serialize_private_key(cls.private, cls.password)

    def test_round_trip(self):
        for data in (b"", b"Hello", bytes(range(256))):
            encrypted = CryptoManager.encrypt_file(data, self.public)
            self.assertEqual(CryptoManager.decrypt_file(encrypted, self.pem, self.password), data)

    def test_tampering(self):
        encrypted = CryptoManager.encrypt_file(b"Hello", self.public)
        raw = bytearray(base64.b64decode(encrypted))
        raw[-1] ^= 1
        with self.assertRaises(Exception):
            CryptoManager.decrypt_file(base64.b64encode(raw), self.pem, self.password)

    def test_wrong_password(self):
        encrypted = CryptoManager.encrypt_file(b"Hello", self.public)
        with self.assertRaises(Exception):
            CryptoManager.decrypt_file(encrypted, self.pem, "wrong-password")

    def test_random_encryption(self):
        self.assertNotEqual(CryptoManager.encrypt_file(b"Hello", self.public), CryptoManager.encrypt_file(b"Hello", self.public))

if __name__ == "__main__":
    unittest.main()
