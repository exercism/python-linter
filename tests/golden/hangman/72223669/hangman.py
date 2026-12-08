# Game status categories
# Change the values as you see fit
STATUS_WIN = 'win'
STATUS_LOSE = 'lose'
STATUS_ONGOING = 'ongoing'


class Hangman:
    def __init__(self, word):
        self.remaining_guesses = 9
        self.status = STATUS_ONGOING

        if not word.isalpha():
            raise ValueError('Please insert a word containing only letters.')

        self._word = word.lower()
        self.masked_word = ['_'] * len(word)
        self.guessed_characters = set()

    def guess(self, char):
        if self.status != STATUS_ONGOING:
            raise ValueError('The game has already ended.')
        
        if char.lower() in self._word and not char.lower() in self.guessed_characters:
            self.remove_mask(char)
            if not any([c == '_' for c in self.masked_word]):
                self.status = STATUS_WIN
            self.guessed_characters.add(char)
        else:
            self.remaining_guesses -= 1
        
        if self.remaining_guesses < 0:
            self.status = STATUS_LOSE

    def remove_mask(self, char):
        for idx, word_char in enumerate(self._word):
            if char == word_char:
                self.masked_word[idx] = word_char            

    def get_masked_word(self):
        return ''.join(self.masked_word)

    def get_status(self):
        return self.status
