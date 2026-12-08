class TreeNode:
    def __init__(self, data, left=None, right=None):
        self.data = data
        self.left = left
        self.right = right

    def __str__(self):
        return f'TreeNode(data={self.data}, left={self.left}, right={self.right})'


class BinarySearchTree:
    def __init__(self, tree_data):
        self.root = None
        for data in tree_data:
            self.insert_node(self.root, data)

    def __iter__(self):
        return iter((node.data for node in self.inorder(self.root)))

        
    def data(self):
        return self.root

    def sorted_data(self):
        return list(self)

    def insert_node(self, node, data):
        if node is None:
            self.root = TreeNode(data)
        elif data <= node.data:
            if node.left is None:
                node.left = TreeNode(data)
            else:
                self.insert_node(node.left, data)
        else:
            if node.right is None:
                node.right = TreeNode(data)
            else:
                self.insert_node(node.right, data)

    @classmethod
    def inorder(cls, node):
        if node is not None:
            for left in cls.inorder(node.left):
                yield left
            yield node
            for right in cls.inorder(node.right):
                yield right