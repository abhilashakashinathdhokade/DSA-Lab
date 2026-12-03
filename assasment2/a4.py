class Node:
    def __init__(self,val):
        self.val=val
        self.Left=None
        self.Right=None

class BST:
    def __init__(self):
        self.root=None

    def insert(self,root,val):
        if root is None:
            return Node(val)

        if val<root.val:
            root.Left=self.insert(root.Left,val)

        else:
            root.Right=self.insert(root.Right,val) 

        return root    

    def search(self,root,key):
        if root is None:
            return False
        if key==root.val:
            return True

        if key<root.val:
            return self.search(root.Left,key)

        else:
            return self.search(root.Right,key)

    def inorder(self,root):
        if root is None:
            return
        self.inorder(root.Left)
        print(root.val,end=" ")
        self.inorder(root.Right)

    def preorder(self,root):
        if root is None:
            return
        print(root.val,end=" ")
        self.preorder(root.Left)
        self.preorder(root.Right)


    def postorder(self,root):
        if root is None:
            return
        self.postorder(root.Left)
        self.postorder(root.Right)
        print(root.val,end=" ")

    def min(self,root):
        if root is None:
            return
        while root.Left is not None:
            root=root.Left
        return root.val


    def max(self,root):
        if root is None:
            return
        while root.Right is not None:
            root=root.Right
        return root.val        
b=BST()
values=[45, 78, 32, 89, 56, 92, 67, 34, 85, 73, 61, 98]
for i in values:
    b.root=b.insert(b.root,i)             
print(b.search(b.root,100))

b.inorder(b.root)
print("\n")
b.preorder(b.root)
print("\n")
b.postorder(b.root)
print("\n")
print(b.min(b.root))
print(b.max(b.root))
