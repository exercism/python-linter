import secrets
import string

class Cipher:

    def __init__(self, key=None):
        if key is None:
            # Generate a cryptographically strong 100-character lowercase key
            self.key = "".join(secrets.choice(string.ascii_lowercase) for _ in range(100))
        else:
            # Validate that the key contains only lowercase alphabetical characters
            if not key or not key.isalpha() or not key.islower():
                raise ValueError("Key must be a non-empty string of lowercase letters.")
            self.key = key

    def encode(self, text):
        return self._transform(text, direction=1)

    def decode(self, text):
        return self._transform(text, direction=-1)

    def _transform(self, text, direction):
        result = []
        key_len = len(self.key)
        
        for i, char in enumerate(text):
            # Calculate the shift value based on the current position's key character
            shift = (ord(self.key[i % key_len]) - ord('a')) * direction
            
            # Perform rotation inside the a-z lowercase alphabet range
            base = ord('a')
            new_char = chr((ord(char) - base + shift) % 26 + base)
            result.append(new_char)
            
        return "".join(result)
import secrets
import string

class Cipher:

    def __init__(self, key=None):
        if key is None:
            # Generate a cryptographically strong 100-character lowercase key
            self.key = "".join(secrets.choice(string.ascii_lowercase) for _ in range(100))
        else:
            # Validate that the key contains only lowercase alphabetical characters
            if not key or not key.isalpha() or not key.islower():
                raise ValueError("Key must be a non-empty string of lowercase letters.")
            self.key = key

    def encode(self, text):
        return self._transform(text, direction=1)

    def decode(self, text):
        return self._transform(text, direction=-1)

    def _transform(self, text, direction):
        result = []
        key_len = len(self.key)
        
        for i, char in enumerate(text):
            # Calculate the shift value based on the current position's key character
            shift = (ord(self.key[i % key_len]) - ord('a')) * direction
            
            # Perform rotation inside the a-z lowercase alphabet range
            base = ord('a')
            new_char = chr((ord(char) - base + shift) % 26 + base)
            result.append(new_char)
            
        return "".join(result)
import secrets
import string

class Cipher:

    def __init__(self, key=None):
        if key is None:
            # Generate a cryptographically strong 100-character lowercase key
            self.key = "".join(secrets.choice(string.ascii_lowercase) for _ in range(100))
        else:
            # Validate that the key contains only lowercase alphabetical characters
            if not key or not key.isalpha() or not key.islower():
                raise ValueError("Key must be a non-empty string of lowercase letters.")
            self.key = key

    def encode(self, text):
        return self._transform(text, direction=1)

    def decode(self, text):
        return self._transform(text, direction=-1)

    def _transform(self, text, direction):
        result = []
        key_len = len(self.key)
        
        for i, char in enumerate(text):
            # Calculate the shift value based on the current position's key character
            shift = (ord(self.key[i % key_len]) - ord('a')) * direction
            
            # Perform rotation inside the a-z lowercase alphabet range
            base = ord('a')
            new_char = chr((ord(char) - base + shift) % 26 + base)
            result.append(new_char)
            
        return "".join(result)
import secrets
import string

class Cipher:

    def __init__(self, key=None):
        if key is None:
            # Generate a cryptographically strong 100-character lowercase key
            self.key = "".join(secrets.choice(string.ascii_lowercase) for _ in range(100))
        else:
            # Validate that the key contains only lowercase alphabetical characters
            if not key or not key.isalpha() or not key.islower():
                raise ValueError("Key must be a non-empty string of lowercase letters.")
            self.key = key

    def encode(self, text):
        return self._transform(text, direction=1)

    def decode(self, text):
        return self._transform(text, direction=-1)

    def _transform(self, text, direction):
        result = []
        key_len = len(self.key)
        
        for i, char in enumerate(text):
            # Calculate the shift value based on the current position's key character
            shift = (ord(self.key[i % key_len]) - ord('a')) * direction
            
            # Perform rotation inside the a-z lowercase alphabet range
            base = ord('a')
            new_char = chr((ord(char) - base + shift) % 26 + base)
            result.append(new_char)
            
        return "".join(result)
import secrets
import string

class Cipher:

    def __init__(self, key=None):
        if key is None:
            # Generate a cryptographically strong 100-character lowercase key
            self.key = "".join(secrets.choice(string.ascii_lowercase) for _ in range(100))
        else:
            # Validate that the key contains only lowercase alphabetical characters
            if not key or not key.isalpha() or not key.islower():
                raise ValueError("Key must be a non-empty string of lowercase letters.")
            self.key = key

    def encode(self, text):
        return self._transform(text, direction=1)

    def decode(self, text):
        return self._transform(text, direction=-1)

    def _transform(self, text, direction):
        result = []
        key_len = len(self.key)
        
        for i, char in enumerate(text):
            # Calculate the shift value based on the current position's key character
            shift = (ord(self.key[i % key_len]) - ord('a')) * direction
            
            # Perform rotation inside the a-z lowercase alphabet range
            base = ord('a')
            new_char = chr((ord(char) - base + shift) % 26 + base)
            result.append(new_char)
            
        return "".join(result)
