'''
a zipper access class into a binary tree.
The binary tree is dictionary based. Each entry holds a value, left and right
the classs can only hold a single tree, the instances share it.
'''

class Zipper:
    '''
    a binary tree zipper
    '''
    # the single reference to the tree
    top = None
    
    @ staticmethod
    def from_tree(tree):
        '''
        setup the reference to the tree
        '''
        Zipper.top = tree
        return Zipper()

    def __init__(self, path = []):
        '''
        an instance must hold a path to the position in the tree 
        '''
        self.path = path

    def value(self):
        '''
        provide the value at the current position
        '''
        localtop = self._traverse()
        return localtop['value']

    def set_value(self, value):
        '''
        replace the value at the current position
        '''
        localtop = self._traverse()
        localtop['value'] = value
        return self

    def set_left(self, left):
        '''
        replace the left child
        '''
        localtop = self._traverse()
        localtop['left'] = left
        return self

    def set_right(self, right):
        '''
        replace the right chile
        '''
        localtop = self._traverse()
        localtop['right'] = right
        return self

    def left(self):
        '''
        provide a new zipper with the position to the left
        '''
        localtop = self._traverse()
        if localtop['left'] is None:
            return None
        return Zipper(self.path + ['left'])

    def right(self):
        '''
        provide a new zipper with the position to the right
        '''
        localtop = self._traverse()
        if localtop['right'] is None:
            return None
        return Zipper(self.path + ['right'])

    def up(self):
        '''
        provide a new zipper with the position one level up
        '''
        if len(self.path) == 0:
            return None
        return Zipper(self.path[:-1])

    def to_tree(self):
        '''
        provide the whole tree
        '''
        return Zipper.top

    def _traverse(self):
        '''
        helper function to expand the path to a position
        '''
        if Zipper.top is None:
            return None
        position = Zipper.top
        for step in self.path:
            position = position[step]
        return position
