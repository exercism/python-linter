# checks: unexpected-special-method-signature, invalid-str-returned
"""Special methods with the wrong parameters, and __str__ that returns something else."""


class Box:
    """A container with special methods."""

    def __init__(self, items):
        self.items = items

    def __len__(self, extra):  # [unexpected-special-method-signature]
        return len(self.items) + extra

    def __getitem__(self):  # [unexpected-special-method-signature]
        return self.items[0]

    def __eq__(self, other, strict=False):
        return strict or self.items == other.items

    def __exit__(self, exc_type, value):  # [unexpected-special-method-signature]
        return False

    def __call__(self, *args, **kwargs):
        return args, kwargs

    def __str__(self):  # [invalid-str-returned]
        return int(len(self.items))


class Label:
    """__str__ variations."""

    def __init__(self, text):
        self.text = text

    def __str__(self):  # [invalid-str-returned]
        return ["label"]

    def __repr__(self):
        return f"Label({self.text})"


class Empty:
    """__str__ without a return statement returns None."""

    def __str__(self):  # [invalid-str-returned]
        print("empty")


class Name:
    """__str__ that returns strings."""

    def __init__(self, text):
        self.text = text

    def __str__(self):
        if self.text:
            return self.text
        return "nothing"
