class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    def insert(self, root, val):
        if root is None:
            return Node(val)
        if val < root.val:
            root.left = self.insert(root.left, val)
        else:
            root.right = self.insert(root.right, val)
        return root

    def inorder(self, root):
        if root is None:
            return []
        return self.inorder(root.left) + [root.val] + self.inorder(root.right)

    def preorder(self, root):
        if root is None:
            return []
        return [root.val] + self.preorder(root.left) + self.preorder(root.right)

    def postorder(self, root):
        if root is None:
            return []
        return self.postorder(root.left) + self.postorder(root.right) + [root.val]


if __name__ == "__main__":
    bst = BST()
    values = [34, 32, 61, 73, 67, 56, 85, 98, 92, 89, 78, 45]
    for v in values:
        bst.root = bst.insert(bst.root, v)

    print("Inorder (sorted):", bst.inorder(bst.root))
    print("Preorder:        ", bst.preorder(bst.root))
    print("Postorder:       ", bst.postorder(bst.root))