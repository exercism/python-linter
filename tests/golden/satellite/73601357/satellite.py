
def tree_from_traversals(preorder, inorder):
    if len(preorder) != len(inorder):
        raise ValueError("traversals must have the same length")

    if len(set(preorder)) != len(preorder) or len(set(inorder)) != len(inorder):
        raise ValueError("traversals must contain unique items")

    if set(preorder) != set(inorder):
        raise ValueError("traversals must have the same elements")

    if not preorder:
        return {}

    def build(pre, ino):
        if not pre:
            return {}

        root = pre[0]
        root_index = ino.index(root)

        left_inorder = ino[:root_index]
        right_inorder = ino[root_index + 1:]

        left_size = len(left_inorder)

        left_preorder = pre[1:left_size + 1]
        right_preorder = pre[left_size + 1:]

        return {
            "v": root,
            "l": build(left_preorder, left_inorder),
            "r": build(right_preorder, right_inorder),
        }

    try:
        return build(preorder, inorder)
    except (ValueError, IndexError):
        raise ValueError("traversals must have the same elements")

