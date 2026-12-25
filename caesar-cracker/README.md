# Caesar Cipher Cryptanalysis Tool

A Python command-line tool for encrypting, decrypting, and **cracking Caesar ciphers without knowing the key**, using frequency analysis and chi-squared statistical scoring.

## What it does

- `encrypt` / `decrypt` with a known key
- `crack` — recovers the key and plaintext from ciphertext alone

## How it works

1. **Brute force**: try all 26 possible keys
2. **Chi-squared scoring**: compare each candidate's letter frequency distribution against known English letter frequencies — lower score = more English-like
3. **Word bonus**: subtract a bonus for each common English word found, to handle short texts where frequency statistics are unreliable

## Usage

```bash
# Encrypt
python cli.py encrypt "HELLO WORLD" --key 3
# -> KHOOR ZRUOG

# Decrypt
python cli.py decrypt "KHOOR ZRUOG" --key 3
# -> HELLO WORLD

# Crack without the key
python cli.py crack "KHOOR ZRUOG"
```

### Sample crack output

```text
Sample crack output:
Top 5 candidates:

1. Key  3 | score -1.1649 | HELLO WORLD
2. Key  6 | score 2.3954 | EBIIL TLOIA
3. Key 14 | score 2.4783 | WTAAD LDGAS
...
```

## Verification

- Known test vector: `encrypt("HELLO", 3) == "KHOOR"`
- Round-trip: `decrypt(encrypt(text, k), k) == text`
- Crack recovery: the correct key is recovered for both short and long ciphertexts

Run the tests:

```bash
python -m unittest discover -s tests -v
```

## Project structure

```text
caesar-cracker/
├── caesar.py          # encrypt / decrypt core
├── analyzer.py        # frequency analysis, chi-squared scoring, crack()
├── cli.py             # command-line interface
├── tests/
│   └── test_caesar.py # unit tests
└── README.md
```