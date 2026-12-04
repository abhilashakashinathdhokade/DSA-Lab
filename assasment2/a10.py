#level order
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

    def level_order(self, root):
        if root is None:
            return []

        result = []
        queue = deque([root])

        while queue:
            node = queue.popleft()
            result.append(node.val)

            if node.left is not None:
                queue.append(node.left)
            if node.right is not None:
                queue.append(node.right)

        return result

    def count_nodes(self, root):
        if root is None:
            return 0
        return 1 + self.count_nodes(root.left) + self.count_nodes(root.right)


if __name__ == "__main__":
    bst = BST()
    values = [34, 32, 61, 73, 67, 56, 85, 98, 92, 89, 78, 45]
    for v in values:
        bst.root = bst.insert(bst.root, v)

    print("Level-order (BFS):", bst.level_order(bst.root))
    print("Total nodes:      ", bst.count_nodes(bst.root))