
from collections import deque


class RelativeDistance:
    def __init__(self, family_tree):
        self.family_tree = family_tree

        # Build an undirected graph of family relationships.
        self.graph = {person: set() for person in family_tree}

        for parent, children in family_tree.items():
            for child in children:
                self.graph.setdefault(child, set())

                # Parent-child relationship.
                self.graph[parent].add(child)
                self.graph[child].add(parent)

        # Add sibling relationships.
        for children in family_tree.values():
            for person in children:
                for sibling in children:
                    if person != sibling:
                        self.graph[person].add(sibling)

    def degree_of_separation(self, person_a, person_b):
        if person_a not in self.graph:
            raise ValueError("Person A not in family tree.")

        if person_b not in self.graph:
            raise ValueError("Person B not in family tree.")

        if person_a == person_b:
            return 0

        queue = deque([(person_a, 0)])
        visited = {person_a}

        while queue:
            person, distance = queue.popleft()

            for relative in self.graph[person]:
                if relative == person_b:
                    return distance + 1

                if relative not in visited:
                    visited.add(relative)
                    queue.append((relative, distance + 1))

        raise ValueError("No connection between person A and person B.")
