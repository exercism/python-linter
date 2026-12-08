

class CustomSet:
    def __init__(self, elements=[]):
        self.size = 8
        self.set_arr = [[] for _ in range(self.size)]
        self.count = 0
        
        for val in elements:
            self.add(val)
        
    def _index(self, val: int):
        return hash(val) & (self.size - 1)

    def isempty(self):
        for lst in self.set_arr:
            if lst:
                return False
        return True

    def __contains__(self, element):
        for val in self.set_arr[self._index(element)]:
            if val == element:
                return True
        return False
            
    def issubset(self, other):
        for val in self:
            if val not in other:
                return False
        return True

    def isdisjoint(self, other):
        for val in self:
            if val in other:
                return False
        return True
    
    def __iter__(self):
        for lst in self.set_arr:
            for val in lst:
                yield val

    def __eq__(self, other):
        if len(self) != len(other):
            return False
        for val in other:
            if val not in self:
                return False
        return True
        
        

    def add(self, element: int):
        if element in self:
            return 
        self.set_arr[self._index(element)].append(element)
        self.count += 1
        
        if len(self) / self.size > .66:
            self._resize


    def intersection(self, other):
        if self.isempty():
            return CustomSet()
        new_set = CustomSet()
        for val in self:
            if val in other:
                new_set.add(val)
        return new_set
                
    def __sub__(self, other):
        new_set = CustomSet()
        for val in self:
            if val not in other:
                new_set.add(val)
        return new_set
        
            
    def __add__(self, other):
        new_set = CustomSet()
        for val in other:
            new_set.add(val)
        for val in self:
            new_set.add(val)
        return new_set
    
    def __len__(self):
        return self.count
    
    def _resize(self):
        self.size *= 2
        new_arr = [[] for _ in range(self.size)]
        for val in self:
            new_arr[self._index(val)].append(val)
        self.set_arr = new_arr
        
    def __repr__(self) -> str:
        if not self.count:
            return f"{self.__class__.__name__}()"
        items = ", ".join(repr(val) for val in self)
        return f"{{{items}}}"
        
if __name__ == '__main__':
    x  = CustomSet([1,2,3,4,5,6])
    y  = CustomSet([4,5,6,7,8,9])
    
    w = x + y
    z = x - y
    print(w)
    print(z)
    print(x)

        
            
        
