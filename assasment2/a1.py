#supermarket product management

class Node:
    def __init__(self,pid,pname,quantity,price):
        self.pid=pid
        self.pname=pname
        self.quantity=quantity
        self.price=price
        self.next=None

class ProductList:
    def __init__(self):
        self.head=None
#adding a new poduct
    def add(self,pid,pname,quantity,price):
        new = Node(pid,pname,quantity,price)
        if self.head is None:
            self.head=new
        else:
            temp=self.head
            while temp.next:
                temp=temp.next
            temp.next=new

    def search(self,pid):
        temp=self.head
        if self.head is None:
            print("empty list")
        while temp:
            if temp.pid==pid:
                print("id found")
                return
            temp=temp.next
        else:
            print("not found")  

    def update(self,pid,quantity):
        temp=self.head

        while temp:
            if temp.pid==pid:
                temp.quantity=quantity
                print("qty updated")
                return
            temp=temp.next
        else:
            print("id not found")            

    def traverse(self):
        temp=self.head
        if self.head is None:
            print("list is empty")
            return
        else:
            while temp   is not  None:
                print(temp.pid,end="->")
                temp=temp.next
                    
    def min_max(self):
        temp=self.head
        min=temp.price
        max=temp.price

        if temp is None:
            print("empty list")
        while temp:
            if temp.price>max:
                max=temp.price
            if temp.price<min:    
                min=temp.price
            temp=temp.next
        print("\nmax",max)
        print("min",min)        

    def delete(self,pid):
        temp=self.head
        prev=None
        if temp is None:
            print("list is empty")
        if temp.pid==pid:
            self.head=self.head.next
            return
        while temp:
            if temp.pid==pid:
                prev.next=temp.next
                return
            else:
                prev=temp
                temp=temp.next


p=ProductList()

p.add(1,"pen",40,1000)
p.add(2,"book",50,500)
p.add(3,"notebook",6,560)
p.search(2)
p.update(1,20)
p.traverse()
p.min_max()
p.delete(2)
p.traverse()