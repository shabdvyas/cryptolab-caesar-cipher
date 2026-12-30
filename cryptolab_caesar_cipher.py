"""Caesar cipher tool: encrypt, decrypt and brute-force all 25 shifts.

Educational only -- the Caesar cipher offers no real security.
"""
from collections import Counter

# Rough English letter frequencies (%) used to score brute-force candidates.
ENGLISH_FREQ = {
    'e': 12.7, 't': 9.1, 'a': 8.2, 'o': 7.5, 'i': 7.0, 'n': 6.7, 's': 6.3,
    'h': 6.1, 'r': 6.0, 'd': 4.3, 'l': 4.0, 'c': 2.8, 'u': 2.8, 'm': 2.4,
    'w': 2.4, 'f': 2.2, 'g': 2.0, 'y': 2.0, 'p': 1.9, 'b': 1.5, 'v': 1.0,
    'k': 0.8, 'j': 0.15, 'x': 0.15, 'q': 0.10, 'z': 0.07,
}


def shift_char(ch: str, shift: int) -> str:
    if 'a' <= ch <= 'z':
        return chr((ord(ch) - 97 + shift) % 26 + 97)
    if 'A' <= ch <= 'Z':
        return chr((ord(ch) - 65 + shift) % 26 + 65)
    return ch


def encrypt(text: str, shift: int) -> str:
    return ''.join(shift_char(c, shift) for c in text)


def decrypt(text: str, shift: int) -> str:
    return encrypt(text, -shift)


def chi_squared(text: str) -> float:
    letters = [c.lower() for c in text if c.isalpha()]
    if not letters:
        return float('inf')
    counts = Counter(letters)
    total = len(letters)
    score = 0.0
    for letter, freq in ENGLISH_FREQ.items():
        expected = total * freq / 100.0
        observed = counts.get(letter, 0)
        score += (observed - expected) ** 2 / expected
    return score


def brute_force(ciphertext: str) -> list[tuple[int, str, float]]:
    """Return every candidate decryption, best (lowest chi-squared) first."""
    candidates = [(s, decrypt(ciphertext, s), chi_squared(decrypt(ciphertext, s)))
                  for s in range(26)]
    return sorted(candidates, key=lambda item: item[2])


def demo() -> None:
    message = "The quick brown fox jumps over the lazy dog near the river bank"
    shift = 13
    ciphertext = encrypt(message, shift)
    recovered = decrypt(ciphertext, shift)
    print("=== Caesar Cipher Tool ===")
    print(f"Plaintext : {message}")
    print(f"Shift     : {shift} (ROT13)")
    print(f"Ciphertext: {ciphertext}")
    print(f"Decrypted : {recovered}")
    assert recovered == message

    secret = "meet me at the old bridge at midnight and bring the notebook"
    hidden = encrypt(secret, 7)
    print(f"\nBrute-forcing: {hidden}")
    for rank, (s, text, score) in enumerate(brute_force(hidden)[:3], 1):
        print(f"  #{rank} shift={s:2d} chi2={score:7.2f}  {text}")
    best_shift, best_text, _ = brute_force(hidden)[0]
    assert best_shift == 7 and best_text == secret
    print("Round-trip and brute-force recovery verified.")


if __name__ == "__main__":
    demo()
