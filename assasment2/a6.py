class Node:
    def __init__(self,val):
        self.val=val
        self.left=None
        self.right=None

class BST:
    def __init__(self):
        self.root=None

    def insert(self,root,val):
        if root is None:
            return Node(val)
         
        if val<root.val:
            root.left=self.insert(root.left,val)
        else:
            root.right=self.insert(root.right,val)
        return root

    
    def search(self,root,key):
        if root is None:
            return False
        if key==root.val:
            return True

        if key<root.val:
            return self.search(root.left,key)
        else:
            return self.search(root.Right,key)
        

b=BST()
values=[34, 32, 61, 73, 67, 56, 85, 98, 92, 89, 78, 45]
for i in values:
    b.root=b.insert(b.root,i)
print(b.search(b.root,34))    