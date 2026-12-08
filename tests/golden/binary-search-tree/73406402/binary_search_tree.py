class TreeNode:
    def __init__(self, data, left=None, right=None):
        self.data = data
        self.left = left
        self.right = right

    def __str__(self):
        return f"TreeNode(data={self.data}, left={left}, right={right})"


class BinarySearchTree:
    def __init__(self, tree_data):
        self.root=None
        for item in tree_data:
            self.insert(item)

    def data(self):
        return self.root

    def insert(self, value):
        if self.root is None:
            self.root=TreeNode(value)        
            return
        
        current = self.root
        while True:
            if value <= current.data:
                if current.left is None:
                    current.left=TreeNode(value)
                    break
                current=current.left

            else:
                if current.right is None:
                    current.right = TreeNode(value)
                    break
                current = current.right

    def sorted_data(self):
        result=[]

        def inorder(node):
            if node is None:
                return
            inorder(node.left)
            result.append(node.data)
            inorder(node.right)

        inorder(self.root)
        return result
        