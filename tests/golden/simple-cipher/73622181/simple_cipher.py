
import secrets
import string


class Cipher:
    def __init__(self, key=None):
        if key is None:
            self.key = ''.join(
                secrets.choice(string.ascii_lowercase)
                for _ in range(100)
            )
        else:
            if not key or not key.isalpha() or not key.islower():
                raise ValueError("Invalid key")
            self.key = key

    def encode(self, text):
        result = []

        for i, char in enumerate(text):
            shift = ord(self.key[i % len(self.key)]) - ord('a')
            encoded = (ord(char) - ord('a') + shift) % 26
            result.append(chr(encoded + ord('a')))

        return ''.join(result)

    def decode(self, text):
        result = []

        for i, char in enumerate(text):
            shift = ord(self.key[i % len(self.key)]) - ord('a')
            decoded = (ord(char) - ord('a') - shift) % 26
            result.append(chr(decoded + ord('a')))

        return ''.join(result)
