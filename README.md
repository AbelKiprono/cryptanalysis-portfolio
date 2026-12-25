# Cryptanalysis Portfolio

Three self-contained, reproducible cryptanalysis projects in Python — built to demonstrate practical cryptanalytic skill, statistical analysis, and verifiable reference solutions.

| Project | Technique | What it proves |
|---|---|---|
| [Caesar Cipher Cracker](caesar-cracker/) | Frequency analysis + chi-squared scoring | Brute-force cryptanalysis, statistical scoring, test-driven verification |
| [Vigenère Cipher Automatic Cracker](vigenere-cracker/) | Coincidence index + per-column chi-squared + coordinate ascent on a bigram language model | Multi-stage attack design, key-length detection, joint optimization over key space |
| [Cryptopals Set 1 Challenge 6](cryptopals-challenge6/) | Hamming-distance key-length detection + single-byte XOR per column | Bit-level analysis, transposition, printable-byte filtering, re-encryption verification |

Each project includes:

- **Runnable code** (`cli.py` + core modules)
- **Unit tests** (`python -m unittest discover -s tests -v`)
- **Known test vectors** and round-trip / re-encryption verification
- **A project README** documenting the attack and reproduction steps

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
```

## Verification

Every project verifies results at three levels:

### Known test vectors

- Caesar: `encrypt("HELLO", 3) == "KHOOR"`
- Vigenère: `encrypt("ATTACKATDAWN", "LEMON") == "LXFOPVEFRNHR"`
- Cryptopals: `hamming_distance(b"this is a test", b"wokka wokka!!!") == 37`

### Round-trip correctness

`decrypt(encrypt(text, key), key) == text`

### Full attack and re-encryption

1. Recover the key and plaintext from ciphertext alone.
2. Confirm the recovered plaintext equals the original plaintext.
3. Re-encrypt the recovered plaintext with the recovered key.
4. Confirm the result equals the original ciphertext.

Run tests from any project directory:

```bash
cd <project-folder>
python -m unittest discover -s tests -v
```

## Documentation

- [WRITEUP.md](WRITEUP.md) — technical write-up of the Vigenère attack and its implementation pitfalls
- [SECURITY.md](SECURITY.md) — responsible-use notice
- [CONTRIBUTING.md](CONTRIBUTING.md) — project conventions
- [LICENSE](LICENSE) — MIT license

## Skills demonstrated

- **Classical and applied cryptanalysis:** Caesar, Vigenère, and repeating-key XOR
- **Statistical methods:** coincidence index, chi-squared, English bigram scoring, and Hamming distance
- **Optimization:** coordinate ascent over the key space to escape noisy per-column estimates
- **Implementation awareness:** key-index alignment, periodic-key normalization, and printable-byte filtering
- **Verification discipline:** known test vectors, re-encryption checks, and automated unit tests
- **Python:** argparse CLIs, modular code, and `unittest` suites

## Implementation pitfalls documented and fixed

These are real cryptanalysis bugs found while building the projects — the kind of "identify incorrect assumptions and implementation weaknesses" work this portfolio is meant to demonstrate:

- **Space/letter misalignment (Vigenère):** slicing the raw string includes spaces, but encryption advances the key only on alphabetic characters. **Fix:** slice `_letters_only(ciphertext)[i::m]`.
- **Short-column noise (Vigenère):** chi-squared on ~25-letter columns can select wrong Caesar shifts. **Fix:** coordinate ascent over the full key using a bigram language model and word bonus.
- **Periodic-key ambiguity (Cryptopals):** `ICEICEICE = (ICE)³`, so the effective key is `ICE`. **Fix:** normalize with `collapse_key` to the minimal period.
- **Key-length versus plaintext-quality tradeoff (Cryptopals):** an incorrect length can produce plausible-looking garbage. **Fix:** combine plaintext quality with Hamming-distance evidence and guard against lengths with too few bytes per column.

## Project structure

```text
cryptanalysis-portfolio/
├── README.md
├── WRITEUP.md
├── SECURITY.md
├── CONTRIBUTING.md
├── LICENSE
├── .gitignore
├── caesar-cracker/
│   ├── caesar.py
│   ├── analyzer.py
│   ├── cli.py
│   ├── README.md
│   └── tests/
├── vigenere-cracker/
│   ├── vigenere.py
│   ├── analyzer.py
│   ├── cli.py
│   ├── README.md
│   └── tests/
└── cryptopals-challenge6/
    ├── xor.py
    ├── challenge6.py
    ├── make_test_data.py
    ├── cli.py
    ├── ciphertext.txt
    ├── README.md
    └── tests/
    ```
    