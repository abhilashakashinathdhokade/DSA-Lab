class Node:
    def __init__(self,pid,pname,quantity,price):
        self.pid=pid
        self.pname=pname
        self.quantity=quantity
        self.price=price
        self.next=None

class ProductDetails:
    def __init__(self):
        self.head=None
        

#add products
    def add(self,pid,pname,quantity,price):
            new=Node(pid,pname,quantity,price)
            if self.head is None:
                self.head=new
            else:
                temp=self.head
                while temp.next:
                    temp=temp.next
                temp.next=new

    def search(self,key):
        temp=self.head
        if self.head is None:
            print("list is empty")
            return
        while temp:
            if temp.pid==key:
                print("id found")
                return
            temp=temp.next 

        print("not found")  

    def traverse(self):
        temp=self.head
        if self.head is None:
            print("list empty")
        while temp is not None:
            print(temp.pid,end="->")
            temp=temp.next
        print("None")   

    def min_max(self):
        temp=self.head
        min=temp.price
        max=temp.price
        if temp is None:
            print("list empty")
            return
        while temp:
            if temp.price>max:
                max=temp.price
            if temp.price< min:
                min=temp.price
            temp=temp.next
        print("max: ",max)
        print("min: ",min) 

    def delete(self,pid):
        temp=self.head
        prev=None
        if temp is None:
            print("empty")
        if temp.pid==pid:
            self.head=self.head.next
            return
        while temp:
            if temp.pid==pid:
                prev.next=temp.next
                break
            else: 
                prev=temp
                temp=temp.next  
    def displayqty(self,quantity):
        temp=self.head
        if temp is None:
            print("empty")
        print("prod less than ",quantity)
        while temp:
            if quantity>temp.quantity:
                print("name:",temp.pname)
                print("quantity:",temp.quantity) 
            temp=temp.next  

 #main program
p=ProductDetails()

p.add(1,"pen",4,100)
p.add(2,"book",5,1000)                       
p.add(3,"pencil",6,150)
p.search(2)
p.traverse()
p.min_max()
# p.delete(1)
# p.traverse()
p.displayqty(5)