class RelativeDistance:
    def __init__(self, family_tree):
        self.family_tree = family_tree

    def degree_of_separation(self, person_a, person_b):
        people = set(self.family_tree)
        for children in self.family_tree.values():
            people.update(children)

        if person_a not in people:
            raise ValueError("Person A not in family tree.")

        if person_b not in people:
            raise ValueError("Person B not in family tree.")
            
        q = {person_a}
        visited = {person_a}
        distance = 0
        
        while q:
            if person_b in q:
                return distance
            next_q = set()
            for parent, children in self.family_tree.items():
                if parent in q:
                    next_q.update(children)
                if any(child in q for child in children):
                    next_q.add(parent)
                    next_q.update(children)
            next_q -= visited
            visited.update(next_q)
            q = next_q
            distance += 1
        else:
            raise ValueError("No connection between person A and person B.")            