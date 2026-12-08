"""Imports a double-ended queue"""
from collections import deque

"""English -> Pig Latin"""
def translate(text: str) -> str | None:
    """Translates text into Pig Latin"""
    split = text.split()
    translated = []
    for text in split:
        if text.startswith(("a", "e", "i", "o", "u", "xr", "yt")):
            translated.append(text + "ay") 
        elif not text.startswith(("a", "e", "i", "o", "u")) and "qu" in text:
            value = 0
            de_queue = deque(text)
            for letter in text:
                if letter in "aeio":
                    value = text.index(letter)
                    break
            de_queue.rotate(-value)
            rotated_text = ''.join(de_queue)
            translated.append(rotated_text + "ay")
        elif not text.startswith(("a", "e", "i", "o", "u", "y")) and not text.startswith("th") and "y" in text:
            value = 0
            de_queue = deque(text)
            for letter in text:
                if letter == "y":
                    value = text.index(letter)
                    break
            de_queue.rotate(-value)
            rotated_text = ''.join(de_queue)
            translated.append(rotated_text + "ay") 
        elif not text.startswith(("a", "e", "i", "o", "u")) and not "qu" in text:
            print("HII")
            value = 0
            de_queue = deque(text)
            for letter in text:
                if letter in "aeiou":
                    value = text.index(letter)
                    break
            de_queue.rotate(-value)
            rotated_text = ''.join(de_queue)
            translated.append(rotated_text + "ay")
    return ' '.join(translated)