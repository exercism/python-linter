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
            encoded = chr((ord(char) - ord('a') + shift) % 26 + ord('a'))
            result.append(encoded)

        return ''.join(result)

    def decode(self, text):
        result = []

        for i, char in enumerate(text):
            shift = ord(self.key[i % len(self.key)]) - ord('a')
            decoded = chr((ord(char) - ord('a') - shift) % 26 + ord('a'))
            result.append(decoded)

        return ''.join(result)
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
            encoded = chr((ord(char) - ord('a') + shift) % 26 + ord('a'))
            result.append(encoded)

        return ''.join(result)

    def decode(self, text):
        result = []

        for i, char in enumerate(text):
            shift = ord(self.key[i % len(self.key)]) - ord('a')
            decoded = chr((ord(char) - ord('a') - shift) % 26 + ord('a'))
            result.append(decoded)

        return ''.join(result)