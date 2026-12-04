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

    def find_min(self, root):
        if root is None:
            return None
        current = root
        while current.left is not None:
            current = current.left
        return current.val

    def find_max(self, root):
        if root is None:
            return None
        current = root
        while current.right is not None:
            current = current.right
        return current.val

    def height(self, root):
        if root is None:
            return -1  # -1 for empty tree, 0 for single root node
        return 1 + max(self.height(root.left), self.height(root.right))


if __name__ == "__main__":
    bst = BST()
    values = [34, 32, 61, 73, 67, 56, 85, 98, 92, 89, 78, 45]
    for v in values:
        bst.root = bst.insert(bst.root, v)

    print("Min value:", bst.find_min(bst.root))
    print("Max value:", bst.find_max(bst.root))
    print("Height:   ", bst.height(bst.root))