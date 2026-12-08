"""Create an implementation of the Vigenère cipher."""
import secrets

class Cipher:
    """Create the storage needed for the cipher"""
    def __init__(self, key=None):
        self.key = key
        if key is None:
            self.key = self._generate_key()


    def _generate_key(self):
        """Generate a random 100-character key."""
        letters = "abcdefghijklmnopqrstuvwxyz"
        key = ""
        
        for _ in range(100): ## pylint: disable=disallowed-name variable
            key += secrets.choice(letters)
        return key


    def _repeat_key(self, text):
        """make the key same length as text"""
        if not text:
            return ""
        
        repetitions = (len(text) + len(self.key) - 1) // len(self.key)
        newkey = self.key * repetitions
        newkey = newkey[:len(text)]

        return newkey


    def encode(self, text):
        key = self._repeat_key(text)
        encoded_text = ""

        for character, key_character in zip(text, key):
            #cipher calculation goes here
            text_position = ord(character) - 97
            key_position = ord(key_character) - 97
            new_position = (text_position + key_position) % 26
            encoded_character = chr(new_position + 97)
            encoded_text += encoded_character
      
        return encoded_text


    def decode(self, encoded_text): 
        key = self._repeat_key(encoded_text) 
        plaintext = ""
        for character, key_character in zip(encoded_text, key):
            #decode calculation goes here
            text_position = ord(character) - 97
            key_position = ord(key_character) - 97
            new_position = (text_position - key_position) % 26
            decoded_character = chr(new_position + 97)
            plaintext += decoded_character
       
        return plaintext

        
