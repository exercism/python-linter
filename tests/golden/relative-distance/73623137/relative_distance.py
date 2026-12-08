from collections import deque


class RelativeDistance:
    def __init__(self, family_tree):
        self.family_tree = family_tree
        self.graph = {}

        # Add parent-child relationships
        for parent, children in family_tree.items():
            self.graph.setdefault(parent, set())

            for child in children:
                self.graph.setdefault(child, set())

                self.graph[parent].add(child)
                self.graph[child].add(parent)

        # Add sibling relationships
        for parent, children in family_tree.items():
            for i in range(len(children)):
                for j in range(i + 1, len(children)):
                    child1 = children[i]
                    child2 = children[j]

                    self.graph[child1].add(child2)
                    self.graph[child2].add(child1)

    def degree_of_separation(self, person_a, person_b):
        # Check whether both people exist
        if person_a not in self.graph:
            raise ValueError("Person A not in family tree.")

        if person_b not in self.graph:
            raise ValueError("Person B not in family tree.")

        # Same person
        if person_a == person_b:
            return 0

        # Breadth-first search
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

        # No relationship found
        raise ValueError(
            "No connection between person A and person B."
        )
