# Cryptanalysis Portfolio

Three self-contained, reproducible cryptanalysis projects in Python — built to demonstrate practical cryptanalytic skill, statistical analysis, and verifiable reference solutions.

| Project | Technique | What it proves |
|---|---|---|
| [Caesar Cipher Cracker](caesar-cracker/) | Frequency analysis + chi-squared scoring | Brute-force cryptanalysis, statistical scoring, test-driven verification |
| [Vigenère Cipher Automatic Cracker](vigenere-cracker/) | Coincidence index + per-column chi-squared + coordinate ascent on a bigram language model | Multi-stage attack design, key-length detection, joint optimization over key space |
| [Cryptopals Set 1 Challenge 6](cryptopals-challenge6/) | Hamming-distance key-length detection + single-byte XOR per column | Bit-level analysis, transposition, printable-byte filtering, re-encryption verification |

Each project has:

- **Runnable code** (`cli.py` + core modules)
- **Unit tests** (`python -m unittest discover -s tests -v`)
- **Known test vectors** and round-trip / re-encryption verification
- **Its own README** documenting the attack and how to reproduce results

## Quick start

```bash
cd caesar-cracker
python cli.py crack "KHOOR ZRUOG"
# -> Key 3 | HELLO WORLD

cd ../vigenere-cracker
python cli.py crack "<vigenere ciphertext>"
# -> Recovered key: LEMON

cd ../cryptopals-challenge6
python make_test_data.py
python cli.py crack ciphertext.txt
# -> Recovered key: b'SECRETKEY'