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

    def _min_node(self, node):
        current = node
        while current.left is not None:
            current = current.left
        return current

    def delete(self, root, key):
        if root is None:
            return None

        if key < root.val:
            root.left = self.delete(root.left, key)
        elif key > root.val:
            root.right = self.delete(root.right, key)
        else:
            # Case 1 & 2: 0 or 1 child
            if root.left is None:
                return root.right
            if root.right is None:
                return root.left

            # Case 3: 2 children -> swap with inorder successor and delete it
            successor = self._min_node(root.right)
            root.val = successor.val
            root.right = self.delete(root.right, successor.val)

        return root

    def inorder(self, root):
        if root is None:
            return []
        return self.inorder(root.left) + [root.val] + self.inorder(root.right)


if __name__ == "__main__":
    bst = BST()
    values = [34, 32, 61, 73, 67, 56, 85, 98, 92, 89, 78, 45]
    for v in values:
        bst.root = bst.insert(bst.root, v)

    print("Before delete:", bst.inorder(bst.root))
    bst.root = bst.delete(bst.root, 61)  # node with two children
    print("After deleting 61:", bst.inorder(bst.root))