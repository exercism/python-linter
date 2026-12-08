class TreeNode:
    def __init__(self,data, left,right):
        self.data = data
        self.left = left
        self.right = right

    def __str__(self):
        return f'TreeNode(data={self.data}, left={self.left}, right={self.right})'

class BinarySearchTree:
    def __init__(self,number_list):
        self.number_list = number_list
        self.tree = None
        self.sorted_list=[]

    

    def data(self):
        for item in self.number_list:
            if self.tree is None:
                self.tree= TreeNode(item,None,None)

            else:
                tree = self.tree
                while isinstance(tree,TreeNode):
                    if item>tree.data: 
                        if tree.right is None:
                            tree.right = TreeNode(item,None,None)
                            break
                        else:
                            tree=tree.right


                    elif item<=tree.data:
                        if tree.left is None:
                            tree.left = TreeNode(item,None,None)
                            break
                        else:
                            tree=tree.left

                    else:
                        break

        return self.tree

    def sorted_data(self,current_tree=None):
        if self.tree is None:
            self.data()
        
        tree = self.tree if current_tree is None else current_tree 
        x,y,z = tree.left, tree.data, tree.right
        if isinstance(x,TreeNode):
            self.sorted_data(x)
        else:
            self.sorted_list.append(x) if x is not None else None
        if isinstance(y,TreeNode):
            self.sorted_data(y)
        else:
            self.sorted_list.append(y) if y is not None else None

        if isinstance(z,TreeNode):
            self.sorted_data(z) 
        else:
            self.sorted_list.append(z) if z is not None else None

        return self.sorted_list
















