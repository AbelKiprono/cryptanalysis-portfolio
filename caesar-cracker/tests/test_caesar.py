import unittest
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from caesar import encrypt, decrypt
from analyzer import crack

class TestCaesar(unittest.TestCase):
    def test_roundtrip(self):
        original = "HELLO WORLD"
        self.assertEqual(decrypt(encrypt(original, 3), 3), original)

    def test_known_vector(self):
        self.assertEqual(encrypt("HELLO", 3), "KHOOR")

    def test_crack(self):
        original = "THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG"
        ciphertext = encrypt(original, 3)
        key, plaintext, score = crack(ciphertext)[0]
        self.assertEqual(key, 3)
        self.assertEqual(plaintext, original)

if __name__ == "__main__":
    unittest.main()
