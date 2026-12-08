import random
import string
import itertools

class Robot:
    _all_names = None
    _name_index = 0

    @classmethod
    def _initialize_names(cls):
        if cls._all_names is None:
            letters = string.ascii_uppercase
            digits = string.digits
            
            combinations = itertools.product(letters, letters, digits, digits, digits)
            cls._all_names = ["".join(comb) for comb in combinations]
        
            local_rng = random.Random(42)
            local_rng.shuffle(cls._all_names)

    def __init__(self):
        Robot._initialize_names()
        self._name = None

    @property
    def name(self) -> str:
        if self._name is None:
            self._name = Robot._all_names[Robot._name_index]
            Robot._name_index += 1
        return self._name

    def reset(self):
        
        self._name = None
