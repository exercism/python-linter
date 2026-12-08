from collections import defaultdict
from itertools import combinations
from collections import deque
class RelativeDistance:
    def __init__(self, family_tree):
        self.family_tree = family_tree
        children_tree = {}
        self.relatives = defaultdict(set)
        for parent,children in family_tree.items():
            for child in children:
                children_tree[child]=parent
                self.relatives[child].add(parent)
                self.relatives[parent].add(child)
            for child1,child2 in combinations(children,2):
                self.relatives[child1].add(child2)
                self.relatives[child2].add(child1)
        self.children_tree=children_tree
    def check_relative(self,person_a,person_b):
        if self.family_tree.get(person_a) and person_b in self.family_tree[person_a]:
            return True
        if self.family_tree.get(person_b) and person_a in self.family_tree[person_b]:
            return True
        if self.children_tree.get(person_a) and self.children_tree.get(person_b) and self.children_tree[person_a] == self.children_tree[person_b]:
            return True
        return False
    def aproch_1(self, person_a, person_b):
        degree = 0
        while True:
            if self.check_relative(person_a,person_b):
                degree+=1
                break
            if self.family_tree.get(person_b):
                for child in self.family_tree[person_b]:
                    if self.check_relative(person_a,child):
                        degree+=1
                        break
                    while True:
                        if child not in self.children_tree:
                            break
                        child = self.children_tree[child]
                        if self.check_relative(person_a,child):
                            degree+=1
                            break
                        else:
                            degree+=1
            if not self.children_tree.get(person_b):
                degree+=1
                break
            person_b = self.children_tree[person_b]
            degree+=1
        return degree
    def aproach_2(person_a,person_b):
        G = nx.Digraph()
        for parent,children in self.family_tree.items():
            for child in children:
                G.add_edge(parent,child)
        try:
            shortest_path = nx.shortest_path(G,person_a,person_b)
            path_length = len(shortest_path)-1
            return path_length
        except nx.NetworkXNoPath:
            raise ValueError("No connection between person A and person B.")
    def degree_of_separation(self,person_a,person_b):
        if person_a not in self.relatives:
            raise ValueError("Person A not in family tree.")
        if person_b not in self.relatives:
            raise ValueError("Person B not in family tree.")
        queue = deque([(person_a,0)])
        uniqueness= {person_a}
        while queue:
            current,degree=queue.popleft()
            if current == person_b:
                return degree
            for relative in self.relatives.get(current,[]):
                if relative not in uniqueness:
                    uniqueness.add(relative)
                    queue.append((relative,degree+1))
                    if degree > 14:
                        break
        raise ValueError("No connection between person A and person B.")