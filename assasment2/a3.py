class Node:
    def __init__(self,pid,pname,qty,price):
        self.next=None
        self.pid=pid
        self.pname=pname
        self.qty=qty
        self.price=price

class ProductList:
    def __init__(self):
        self.head=None

#add products
    def add(self,pid,pname,qty,price):
        new=Node(pid,pname,qty,price)
        if self.head is None:
            self.head=new
        else:
            temp=self.head
            while temp.next:
                temp=temp.next
            temp.next=new    
    def traverse(self):
        temp=self.head
        if temp is None:
            print("nothing to display")
            return
        while temp is not None:
                print(temp.pid,end="->")
                temp=temp.next

    def search(self,pid):
        temp=self.head
        if temp is None:
            print("nothing to search")
            return
        while temp is not None:
            if temp.pid==pid:
                print("\nid found")
                return
            temp=temp.next
            
        print("id not found")


p=ProductList()
p.add(1,"pen",4,100)
p.add(2,"book",8,200)
p.add(3,"pencil",10,300)
p.traverse()  
p.search(2)                  