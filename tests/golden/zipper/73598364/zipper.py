def _clone_node(node):
    if node is None:
        return None
    return {
        "value": node["value"],
        "left": node.get("left"),
        "right": node.get("right"),
    }


class Zipper:
    def __init__(self, focus, crumbs=None):
        self._focus = focus
        self._crumbs = list(crumbs) if crumbs else []

    @staticmethod
    def from_tree(tree):
        if tree is None:
            return None
        return Zipper(_clone_node(tree), [])

    def value(self):
        return self._focus["value"]

    def set_value(self, value):
        new_focus = _clone_node(self._focus)
        new_focus["value"] = value
        return Zipper(new_focus, self._crumbs)

    def left(self):
        left_child = self._focus.get("left")
        if left_child is None:
            return None
        crumb = ("left", self._focus["value"], self._focus.get("right"))
        return Zipper(_clone_node(left_child), self._crumbs + [crumb])

    def set_left(self, subtree):
        new_focus = _clone_node(self._focus)
        new_focus["left"] = _clone_node(subtree) if subtree is not None else None
        return Zipper(new_focus, self._crumbs)

    def right(self):
        right_child = self._focus.get("right")
        if right_child is None:
            return None
        crumb = ("right", self._focus["value"], self._focus.get("left"))
        return Zipper(_clone_node(right_child), self._crumbs + [crumb])

    def set_right(self, subtree):
        new_focus = _clone_node(self._focus)
        new_focus["right"] = _clone_node(subtree) if subtree is not None else None
        return Zipper(new_focus, self._crumbs)

    def up(self):
        if not self._crumbs:
            return None
        direction, parent_val, sibling = self._crumbs[-1]
        if direction == "left":
            parent = {
                "value": parent_val,
                "left": _clone_node(self._focus),
                "right": _clone_node(sibling) if sibling is not None else None,
            }
        else:
            parent = {
                "value": parent_val,
                "left": _clone_node(sibling) if sibling is not None else None,
                "right": _clone_node(self._focus),
            }
        return Zipper(parent, self._crumbs[:-1])

    def to_tree(self):
        current = self
        while current._crumbs:
            current = current.up()
        return _clone_node(current._focus)
        