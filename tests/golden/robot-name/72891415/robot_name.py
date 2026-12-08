import random

GLOBAL_NAME_CACHE = set()
UPPERCASE = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
DIGITS = '1234567890'

def _generate_name():
    return ''.join((random.choice(UPPERCASE),
                    random.choice(UPPERCASE),
                    random.choice(DIGITS),
                    random.choice(DIGITS),
                    random.choice(DIGITS)))

    
def choose_name():
    if len(GLOBAL_NAME_CACHE) == 676000:  # 26 * 26 * 10 * 10 * 10
        raise RuntimeError('Namespace is full!')
    name = _generate_name()
    while name in GLOBAL_NAME_CACHE:
        name = _generate_name()
    GLOBAL_NAME_CACHE.add(name)
    return name


class Robot(object):
    def __init__(self):
        self.name = choose_name()

    def reset(self):
        self.__init__()
