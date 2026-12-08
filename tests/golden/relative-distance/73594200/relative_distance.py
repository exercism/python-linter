from collections import defaultdict, deque


class RelativeDistance:

  def __init__(self, family_tree: dict[str, list[str]]):
    self.graph = defaultdict(set)

    for parent, children in family_tree.items():
      self.graph[parent]

      for child in children:
        self.graph[parent].add(child)
        self.graph[child].add(parent)

        for sibling in children:
          if sibling != child:
            self.graph[child].add(sibling)

  def degree_of_separation(self, person_a: str, person_b: str) -> int:
    if person_a not in self.graph and person_b not in self.graph:
      raise ValueError("Person A and Person B not in family tree.")
    if person_a not in self.graph:
      raise ValueError("Person A not in family tree.")
    if person_b not in self.graph:
      raise ValueError("Person B not in family tree.")

    queue = deque([(person_a, 0)])
    visited = {person_a}

    while queue:
      current, distance = queue.popleft()
      if current == person_b:
        return distance

      for relative in self.graph[current]:
        if relative not in visited:
          visited.add(relative)
          queue.append((relative, distance + 1))

    raise ValueError("No connection between person A and person B.")

