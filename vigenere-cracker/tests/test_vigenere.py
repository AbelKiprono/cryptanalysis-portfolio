import unittest
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from vigenere import encrypt, decrypt
from analyzer import crack

PLAINTEXT = (
    "THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG "
    "THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG "
    "ATTACK AT DAWN AND DEFEND THE BRIDGE UNTIL REINFORCEMENTS ARRIVE"
)
KEY = "LEMON"

class TestVigenere(unittest.TestCase):
    def test_roundtrip(self):
        self.assertEqual(decrypt(encrypt(PLAINTEXT, KEY), KEY), PLAINTEXT)

    def test_known_vector(self):
        self.assertEqual(encrypt("ATTACKATDAWN", "LEMON"), "LXFOPVEFRNHR")

    def test_crack_recovers_key_and_plaintext(self):
        ct = encrypt(PLAINTEXT, KEY)
        key, pt, key_len, _ = crack(ct)
        self.assertEqual(len(key), len(KEY))
        self.assertEqual(pt, PLAINTEXT)
        self.assertEqual(encrypt(pt, key), ct)

if __name__ == "__main__":
    unittest.main()