def _shift(ch, shift):
    if ch.isalpha():
        base = ord('A') if ch.isupper() else ord('a')
        return chr((ord(ch) - base + shift) % 26 + base)
    return ch

def encrypt(text, key):
    key = key.upper()
    result = []
    ki = 0
    for ch in text:
        if ch.isalpha():
            result.append(_shift(ch, ord(key[ki % len(key)]) - ord('A')))
            ki += 1
        else:
            result.append(ch)
    return ''.join(result)

def decrypt(text, key):
    key = key.upper()
    result = []
    ki = 0
    for ch in text:
        if ch.isalpha():
            result.append(_shift(ch, -(ord(key[ki % len(key)]) - ord('A'))))
            ki += 1
        else:
            result.append(ch)
    return ''.join(result)