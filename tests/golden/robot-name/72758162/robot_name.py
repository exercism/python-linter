import random, string


class Robot:
    used_names = []

    def __init__(self):
        self.name = ""
        self.reset()

    def reset(self):
        random.seed()
        new_name = ""

        while not new_name or new_name in Robot.used_names:
            new_name = "".join(
                [
                    random.choice(string.ascii_uppercase),
                    random.choice(string.ascii_uppercase),
                    str(random.choice(range(10))),
                    str(random.choice(range(10))),
                    str(random.choice(range(10))),
                ]
            )

            if len(self.name) > 0:
                Robot.used_names.remove(self.name)

        self.name = new_name
        Robot.used_names.append(new_name)
