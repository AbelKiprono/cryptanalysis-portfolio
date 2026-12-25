from collections import Counter
import itertools
from vigenere import decrypt

ENGLISH_FREQ = {
    'A': 0.0817, 'B': 0.0150, 'C': 0.0278, 'D': 0.0425,
    'E': 0.1270, 'F': 0.0223, 'G': 0.0202, 'H': 0.0609,
    'I': 0.0697, 'J': 0.0015, 'K': 0.0077, 'L': 0.0403,
    'M': 0.0241, 'N': 0.0675, 'O': 0.0751, 'P': 0.0193,
    'Q': 0.0010, 'R': 0.0599, 'S': 0.0633, 'T': 0.0906,
    'U': 0.0276, 'V': 0.0098, 'W': 0.0236, 'X': 0.0015,
    'Y': 0.0197, 'Z': 0.0007,
}

ENGLISH_BIGRAMS = {
    "TH": 3.56, "HE": 3.07, "IN": 2.43, "ER": 2.05, "AN": 1.99,
    "RE": 1.85, "ON": 1.76, "AT": 1.49, "EN": 1.45, "ND": 1.35,
    "TI": 1.34, "ES": 1.34, "OR": 1.28, "TE": 1.20, "OF": 1.17,
    "ED": 1.17, "IS": 1.13, "IT": 1.12, "AL": 1.09, "AR": 1.07,
    "ST": 1.05, "TO": 1.04, "NT": 1.04, "NG": 0.95, "SE": 0.93,
    "HA": 0.93, "AS": 0.87, "OU": 0.87, "IO": 0.83, "LE": 0.83,
    "VE": 0.83, "CO": 0.79, "ME": 0.79, "DE": 0.76, "HI": 0.76,
    "RI": 0.73, "RO": 0.73, "IC": 0.70, "NE": 0.69, "EA": 0.69,
    "RA": 0.69, "CE": 0.65, "LI": 0.62, "CH": 0.60, "LL": 0.58,
    "BE": 0.58, "MA": 0.57, "SI": 0.55, "OM": 0.55, "UR": 0.54,
}

COMMON_WORDS = {
    "THE", "AND", "FOR", "ARE", "BUT", "NOT", "YOU", "ALL", "ANY",
    "CAN", "HAD", "HER", "WAS", "ONE", "OUR", "OUT", "DAY", "GET",
    "HAS", "HIM", "HIS", "HOW", "MAN", "NEW", "NOW", "OLD", "SEE",
    "TWO", "WAY", "WHO", "BOY", "DID", "ITS", "LET", "PUT", "SAY",
    "SHE", "TOO", "USE", "HELLO", "WORLD", "THIS", "THAT", "WITH",
    "FROM", "HAVE", "THEY", "WILL", "WOULD", "THERE", "THEIR",
    "WHAT", "ABOUT", "WHICH", "WHEN", "MAKE", "LIKE", "TIME",
    "JUST", "KNOW", "TAKE", "PEOPLE", "INTO", "YEAR", "YOUR",
    "GOOD", "SOME", "COULD", "THEM", "OTHER", "THAN",
    "THEN", "LOOK", "ONLY", "COME", "OVER", "THINK",
    "QUICK", "BROWN", "FOX", "JUMPS", "LAZY", "DOG",
    "ATTACK", "DAWN", "DEFEND", "BRIDGE", "UNTIL", "ARRIVE",
}


def _letters_only(text):
    return ''.join(c for c in text if c.isalpha())


def chi_squared_score(text):
    text = text.upper()
    letters = [c for c in text if c.isalpha()]
    if not letters:
        return float("inf")
    n = len(letters)
    counts = Counter(letters)
    score = 0.0
    for letter, expected in ENGLISH_FREQ.items():
        observed = counts.get(letter, 0) / n
        score += (observed - expected) ** 2 / expected
    return score


def bigram_score(text):
    letters = [c.upper() for c in text if c.isalpha()]
    if len(letters) < 2:
        return 0.0
    return sum(ENGLISH_BIGRAMS.get(a + b, 0.0)
               for a, b in zip(letters, letters[1:]))


def word_bonus(text):
    upper = text.upper()
    words = [w for w in "".join(
        c if c.isalpha() or c == " " else " " for c in upper).split()]
    return 2.0 * sum(1 for w in words if w in COMMON_WORDS)


def index_of_coincidence(text):
    letters = [c.upper() for c in text if c.isalpha()]
    n = len(letters)
    if n < 2:
        return 0.0
    counts = Counter(letters)
    return sum(c * (c - 1) for c in counts.values()) / (n * (n - 1))


def guess_key_length(ciphertext, max_len=20):
    letters = _letters_only(ciphertext)
    scores = []
    for k in range(1, max_len + 1):
        groups = [letters[i::k] for i in range(k)]
        avg = sum(index_of_coincidence(g) for g in groups) / k
        scores.append((k, avg))
    scores.sort(key=lambda x: x[1], reverse=True)
    return scores


def column_shift_candidates(group, n=8):
    scored = []
    for shift in range(26):
        plain = decrypt(group, chr(ord('A') + shift))
        scored.append((shift, chi_squared_score(plain)))
    scored.sort(key=lambda x: x[1])
    return [s for s, _ in scored[:n]]


def recover_key_coordinate(ciphertext, key_len, passes=8):
    """Coordinate ascent on full-text bigram score, starting from per-column chi2."""
    letters = _letters_only(ciphertext)
    cols = [letters[i::key_len] for i in range(key_len)]
    key_shifts = [column_shift_candidates(col, 1)[0] for col in cols]

    def score(shifts):
        key = ''.join(chr(ord('A') + s) for s in shifts)
        plaintext = decrypt(ciphertext, key)
        return bigram_score(plaintext) + word_bonus(plaintext)

    current = score(key_shifts)
    for _ in range(passes):
        improved = False
        for i in range(key_len):
            best_shift, best_sc = key_shifts[i], current
            for s in range(26):
                if s == key_shifts[i]:
                    continue
                trial = key_shifts[:]
                trial[i] = s
                sc = score(trial)
                if sc > best_sc:
                    best_shift, best_sc = s, sc
            if best_shift != key_shifts[i]:
                key_shifts[i] = best_shift
                current = best_sc
                improved = True
        if not improved:
            break

    key = ''.join(chr(ord('A') + s) for s in key_shifts)
    return key, decrypt(ciphertext, key), current


def collapse_key(key):
    n = len(key)
    for d in range(1, n + 1):
        if n % d == 0 and key[:d] * (n // d) == key:
            return key[:d]
    return key


def crack(ciphertext, max_len=20):
    n_letters = sum(1 for c in ciphertext if c.isalpha())
    max_len = max(1, min(max_len, n_letters // 4, 12))

    ioc_scores = guess_key_length(ciphertext, max_len)

    best = None
    for key_len in range(1, max_len + 1):
        key, plaintext, sc = recover_key_coordinate(ciphertext, key_len)
        key = collapse_key(key)
        effective = (round(sc, 2), -len(key))
        if best is None or effective > best[0]:
            best = (effective, key, plaintext, len(key))

    _, key, plaintext, key_len = best
    return key, plaintext, key_len, ioc_scores