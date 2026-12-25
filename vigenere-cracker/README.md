# Vigenère Cipher Automatic Cracker

A Python CLI that recovers the **key length, key, and plaintext** of a Vigenère cipher from ciphertext alone — no key, no key length given.

## What it does

- `encrypt` / `decrypt` with a known key
- `crack` — full automatic attack: discovers key length, recovers key, decrypts

## How the attack works

1. **Key-length detection (coincidence index / IoC)**
   - Split the letters-only ciphertext into `k` column groups.
   - For the correct `k`, each column is a Caesar cipher and its IoC approaches English (~0.065).
   - Wrong `k` mixes positions and IoC drops toward random (~0.038).

2. **Per-column shift recovery (chi-squared)**
   - Each column is cracked as a Caesar cipher by comparing its letter frequency distribution to English frequencies.

3. **Joint optimization (coordinate ascent)**
   - Starting from per-column chi-squared guesses, optimize the whole key one column at a time to maximize a **full-plaintext bigram + word-bonus score**.
   - This corrects noisy per-column guesses: with only ~25 letters per column, unigram chi-squared alone is unreliable, but bigrams across column boundaries (`TH`, `HE`, `QU`, `IC`, `CK`...) are strongly discriminative.

4. **Key normalization**
   - Collapse repeated key patterns (`LEMONLEMON` → `LEMON`).
   - Prefer shorter keys on near-equal scores.

**Important implementation detail:** columns must be sliced from the **letters-only** ciphertext, because encryption advances the key only on alphabetic characters. Slicing the raw text (with spaces) misaligns every column.

## Usage

```bash
# Encrypt
python cli.py encrypt "ATTACK AT DAWN" --key LEMON
# -> LXFOPV EF RNHR

# Decrypt
python cli.py decrypt "LXFOPV EF RNHR" --key LEMON
# -> ATTACK AT DAWN

# Crack without the key
python cli.py crack "<ciphertext>"
```

### Sample crack output

```text
Top IoC candidates (key_len, avg IoC):
  len  7 | IoC 0.0666
  len  5 | IoC 0.0587
  ...

Recovered key length: 5
Recovered key:        LEMON
Plaintext:            THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG ...
```