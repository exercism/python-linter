class RelativeDistance:
    def __init__(self, family_tree):
        pass

    def degree_of_separation(self, person_a, person_b):
        pass

from collections import deque


class RelativeDistance:
    def __init__(self, family_tree):
        self.graph = {}

        for parent, children in family_tree.items():
            self.graph.setdefault(parent, [])

            for child in children:
                self.graph[parent].append(child)
                self.graph.setdefault(child, [])
                self.graph[child].append(parent)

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

from collections import deque


class RelativeDistance:
    def __init__(self, family_tree):
        self.graph = {}

        # Create an undirected family graph
        for parent, children in family_tree.items():
            self.graph.setdefault(parent, set())

            for child in children:
                self.graph.setdefault(child, set())

                self.graph[parent].add(child)
                self.graph[child].add(parent)

            # Connect siblings directly
            for child in children:
                for sibling in children:
                    if child != sibling:
                        self.graph[child].add(sibling)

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
