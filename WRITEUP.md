# Technical Write-Up: Automatic Vigenère Cipher Cryptanalysis



## Abstract



This report describes an automatic attack on the Vigenère cipher that recovers the key length, the key, and the plaintext from ciphertext alone, without any known plaintext or key. The attack combines coincidence-index analysis for key-length detection, chi-squared frequency scoring for per-column shift recovery, and coordinate ascent over a bigram language model for joint key optimization. It also documents two implementation pitfalls encountered during development: column misalignment from including spaces in slices, and local maxima caused by short-column noise.



## 1. Background



The Vigenère cipher encrypts plaintext letter by letter with a repeating key:


C_i = (P_i + K_{i mod m}) mod 26


where `m` is the key length, `K` the key, `P` the plaintext, and `C` the ciphertext. Because each of the `m` key positions acts as an independent Caesar shift, the cipher is vulnerable to a two-stage attack:

1. Determine `m`.
2. For each of the `m` columns, recover its Caesar shift.

## 2. Stage 1 — Key-length detection

### Coincidence index

The coincidence index (IoC) of a text is the probability that two randomly chosen letters are identical:

IoC = Σ n_i (n_i − 1) / (N (N − 1))


where `n_i` is the count of letter `i` and `N` is the total number of letters.

For English text, IoC ≈ 0.065. For uniformly random text, IoC ≈ 0.038.

If we split the ciphertext into `m` columns (taking every `m`-th letter), each column is a Caesar cipher when `m` is the true key length, and its letter distribution matches English — so column IoC ≈ 0.065. When `m` is wrong, letters from different key positions mix, flattening the distribution toward uniform.

The estimated key length is therefore the `m` maximizing the average column IoC over `m` from 1 to a bound.

### Pitfall 1: space misalignment

The first implementation sliced columns with `ciphertext[i::m]` on the **raw string**, including spaces. But encryption advances the key index only on alphabetic characters; spaces consume no key position. Slicing raw text therefore misaligns every column, and column IoC becomes noise.

**Fix**: slice `_letters_only(ciphertext)[i::m]`. This single change was the difference between the attack failing and succeeding.

## 3. Stage 2 — Per-column recovery

Each column is a Caesar cipher. We brute-force all 26 shifts and score the decrypted text by chi-squared distance against known English letter frequencies:

χ² = Σ (observed_i − expected_i)² / expected_i


Lower chi-squared indicates a better fit to English.

### Pitfall 2: short-column noise

With ~25 letters per column, chi-squared is noisy: the true shift frequently ranks outside the top 5 candidates. This was directly observed: for the key `LEMON`, the true shifts for columns 2 and 3 (M and O) did not appear in the column's top-5 chi-squared candidates.

**Fix**: do not trust per-column decisions in isolation. Instead, optimize the **whole key** against a full-plaintext language model.

## 4. Stage 3 — Joint optimization with a bigram model

Per-column decisions are scored independently, but the true plaintext has a strong cross-column signal: adjacent plaintext letters live in consecutive key columns, producing English bigrams (`TH`, `HE`, `QU`, `IC`, `CK`, …).

We score a candidate key by decrypting the full ciphertext and summing:

- English bigram frequency weights over the plaintext, and
- a bonus for each recognized common English word.

The key is then optimized by **coordinate ascent**:

1. Initialize the key from per-column chi-squared best shifts.
2. For each column `i`, try all 26 shifts while holding the others fixed; keep the shift maximizing the full-plaintext score.
3. Repeat over all columns for several passes until no improvement.

This corrects noisy per-column guesses because once neighboring columns are right, the bigram score strongly prefers the correct shift for the noisy column.

## 5. Stage 4 — Key normalization

If the recovered key is periodic, e.g. `ICEICE` = `(ICE)²`, the effective key is the minimal period. The attack collapses the recovered key to its shortest repeating block. This mirrors real-world key equivalence: two keys that differ only by a multiple of the key length decrypt identically.

## 6. Verification

The attack is verified at three levels:

1. **Known test vector**: the classic Vigenère example `ATTACKATDAWN` with key `LEMON` encrypts to `LXFOPVEFRNHR`.
2. **Round-trip**: `decrypt(encrypt(text, key), key) == text`.
3. **Full attack**: encrypt a known long plaintext with a known key; recover key and plaintext from ciphertext alone; assert recovered key = original key, recovered plaintext = original plaintext; then **re-encrypt** recovered plaintext with recovered key and assert equality with the original ciphertext.

## 7. Results

On a 152-character plaintext encrypted with `LEMON`, the attack recovers:

- key length: 5
- key: `LEMON`
- plaintext: exact match

with all three unit tests passing.

## 8. Lessons

- **Alignment with the implementation is part of cryptanalysis.** A mathematically correct attack fails if the data is sliced differently from how the cipher processes it.
- **Statistical tests have minimum-sample-size requirements.** On short columns, per-column recovery is unreliable; joint optimization over the full plaintext compensates.
- **Key equivalence matters.** Periodic keys should be normalized to their minimal period before reporting.
- **Verification must be independent.** Re-encryption against the original ciphertext is a stronger check than checking the plaintext looks English.


