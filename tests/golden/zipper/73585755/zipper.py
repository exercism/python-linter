from copy import deepcopy


class Zipper:
    def __init__(self, focus, crumbs=None):
        self._focus = focus
        self._crumbs = crumbs if crumbs is not None else []

    @staticmethod
    def from_tree(tree):
        if tree is None:
            return None
        return Zipper(deepcopy(tree), [])

    def to_tree(self):
        current = self
        while current._crumbs:
            parent_zipper = current._up_node()
            current = parent_zipper
        return deepcopy(current._focus)

    def value(self):
        return self._focus["value"]

    def set_value(self, new_value):
        updated_focus = {
            "value": new_value,
            "left": self._focus.get("left"),
            "right": self._focus.get("right"),
        }
        return Zipper(updated_focus, list(self._crumbs))

    def left(self):
        left_child = self._focus.get("left")
        if left_child is None:
            return None
        crumb = (
            "left",
            self._focus["value"],
            self._focus.get("right"),
        )
        return Zipper(left_child, self._crumbs + [crumb])

    def set_left(self, subtree):
        updated_focus = {
            "value": self._focus["value"],
            "left": deepcopy(subtree),
            "right": self._focus.get("right"),
        }
        return Zipper(updated_focus, list(self._crumbs))

    def right(self):
        right_child = self._focus.get("right")
        if right_child is None:
            return None
        crumb = (
            "right",
            self._focus["value"],
            self._focus.get("left"),
        )
        return Zipper(right_child, self._crumbs + [crumb])

    def set_right(self, subtree):
        updated_focus = {
            "value": self._focus["value"],
            "left": self._focus.get("left"),
            "right": deepcopy(subtree),
        }
        return Zipper(updated_focus, list(self._crumbs))

    def _up_node(self):
        if not self._crumbs:
            return None
        direction, parent_value, sibling = self._crumbs[-1]
        remaining_crumbs = self._crumbs[:-1]

        if direction == "left":
            parent_node = {
                "value": parent_value,
                "left": self._focus,
                "right": sibling,
            }
        else:
            parent_node = {
                "value": parent_value,
                "left": sibling,
                "right": self._focus,
            }

        return Zipper(parent_node, remaining_crumbs)

    def up(self):
        return self._up_node()