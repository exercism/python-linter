class Zipper:
    def __init__(self, focus, crumbs=()):
        self._focus = focus
        self._crumbs = crumbs

    @staticmethod
    def from_tree(tree):
        if tree is None:
            return None
        return Zipper(tree)

    def value(self):
        return self._focus["value"]

    def set_value(self, value):
        new_focus = {
            "value": value,
            "left": self._focus["left"],
            "right": self._focus["right"],
        }
        return Zipper(new_focus, self._crumbs)

    def left(self):
        if self._focus["left"] is None:
            return None
        crumb = ("left", self._focus["value"], self._focus["right"])
        return Zipper(self._focus["left"], self._crumbs + (crumb,))

    def set_left(self, tree):
        new_focus = {
            "value": self._focus["value"],
            "left": tree,
            "right": self._focus["right"],
        }
        return Zipper(new_focus, self._crumbs)

    def right(self):
        if self._focus["right"] is None:
            return None
        crumb = ("right", self._focus["value"], self._focus["left"])
        return Zipper(self._focus["right"], self._crumbs + (crumb,))

    def set_right(self, tree):
        new_focus = {
            "value": self._focus["value"],
            "left": self._focus["left"],
            "right": tree,
        }
        return Zipper(new_focus, self._crumbs)

    def up(self):
        if not self._crumbs:
            return None
        side, val, sibling = self._crumbs[-1]
        if side == "left":
            parent = {"value": val, "left": self._focus, "right": sibling}
        else:
            parent = {"value": val, "left": sibling, "right": self._focus}
        return Zipper(parent, self._crumbs[:-1])

    def to_tree(self):
        current = self
        while current._crumbs:
            current = current.up()
        return current._focus

    def __eq__(self, other):
        if not isinstance(other, Zipper):
            return NotImplemented
        return self._focus == other._focus and self._crumbs == other._crumbs
