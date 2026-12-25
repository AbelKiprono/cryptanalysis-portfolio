from collections import Counter
from caesar import decrypt

ENGLISH_FREQ = {
    'A': 0.0817, 'B': 0.0150, 'C': 0.0278, 'D': 0.0425,
    'E': 0.1270, 'F': 0.0223, 'G': 0.0202, 'H': 0.0609,
    'I': 0.0697, 'J': 0.0015, 'K': 0.0077, 'L': 0.0403,
    'M': 0.0241, 'N': 0.0675, 'O': 0.0751, 'P': 0.0193,
    'Q': 0.0010, 'R': 0.0599, 'S': 0.0633, 'T': 0.0906,
    'U': 0.0276, 'V': 0.0098, 'W': 0.0236, 'X': 0.0015,
    'Y': 0.0197, 'Z': 0.0007,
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
    "GOOD", "SOME", "COULD", "THEM", "SEE", "OTHER", "THAN",
    "THEN", "NOW", "LOOK", "ONLY", "COME", "OVER", "THINK",
}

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

def word_bonus(text):
    """Lower score = more English-like. Subtract a bonus for each common word found."""
    upper = text.upper()
    words = [w for w in "".join(c if c.isalpha() or c == " " else " " for c in upper).split()]
    bonus = 0.0
    for w in words:
        if w in COMMON_WORDS:
            bonus += 2.0
    return bonus

def crack(ciphertext):
    results = []
    for key in range(26):
        plaintext = decrypt(ciphertext, key)
        score = chi_squared_score(plaintext) - word_bonus(plaintext)
        results.append((key, plaintext, score))
    results.sort(key=lambda x: x[2])
    return results