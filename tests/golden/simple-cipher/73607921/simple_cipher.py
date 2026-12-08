import secrets
import string


class Cipher:
    def __init__(self, key: str | None = None) -> None:
        if key is None:
            self.key = "".join(
                secrets.choice(string.ascii_lowercase) for _ in range(100)
            )
        else:
            self.key = key

    def _shift_char(self, ch: str, shift: int) -> str:
        base = ord("a")
        offset = (ord(ch) - base + shift) % 26
        return chr(base + offset)

    def encode(self, text: str) -> str:
        base = ord("a")
        return "".join(
            self._shift_char(ch, ord(self.key[i % len(self.key)]) - base)
            for i, ch in enumerate(text)
        )

    def decode(self, text: str) -> str:
        base = ord("a")
        return "".join(
            self._shift_char(ch, -(ord(self.key[i % len(self.key)]) - base))
            for i, ch in enumerate(text)
        )