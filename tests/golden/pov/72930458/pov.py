from json import dumps
from copy import deepcopy


class Tree:
    def __init__(self, label, children=None):
        self.label = label
        self.children = children if children is not None else []

    def __dict__(self):
        return {self.label: [c.__dict__() for c in sorted(self.children)]}

    def __str__(self, indent=None):
        return dumps(self.__dict__(), indent=indent)

    def __lt__(self, other):
        return self.label < other.label

    def __eq__(self, other):
        return self.__dict__() == other.__dict__()

    def __hash__(self):
        return hash(self)

    def from_pov(self, from_node):
        if from_node == self.label:
            return self
        now_children = None
        new_children = None
        now_parent = [self]
        new_pov = None
        parent_pov = None
        expected_parent = []
        found = 0
        while not(found):
            for parent in now_parent:
                now_children = parent.children
                for child in now_children:
                    if child.label == from_node:
                        parent_pov = self.from_pov(parent.label)
                        new_pov = [child for child in parent_pov.children if child.label != from_node]
                        new_children = child.children + [Tree(parent.label, new_pov)]
                        return Tree(from_node, new_children)
                    else:
                        expected_parent.append(child)
            if not(expected_parent):
                found = 1
            now_parent = expected_parent.copy()
            expected_parent.clear()
        raise ValueError("Tree could not be reoriented")
                

    def path_to(self, from_node, to_node):
        try:
            self.from_pov(from_node)
        except ValueError as exc:
            raise ValueError("Tree could not be reoriented") from exc
        try:
            self.from_pov(to_node)
        except ValueError as exc:
            raise ValueError("No path found") from exc
        my_pov = self.from_pov(from_node)
        if to_node == my_pov.label:
            return [my_pov.label]
        now_parent = [my_pov]
        now_children = None
        expected_parent = []
        while True:
            for parent in now_parent:
                now_children = parent.children
                for child in now_children:
                    if child.label == to_node:
                        return self.path_to(from_node, parent.label) + [child.label]
                    else:
                        expected_parent.append(child)
            now_parent = expected_parent.copy()
            expected_parent.clear()
