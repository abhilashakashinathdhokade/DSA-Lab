class Node:
    def __init__(self,rollno,name,marks):
        self.rollno=rollno
        self.name=name
        self.marks=marks
        self.next=None

class SLL:
    def __init__(self):
        self.head=None

    def append(self,new_node): 
        if self.head is None:
            self.head=new_node
        else:
            temp=self.head
            while (temp.next):
                temp=temp.next
            temp.next=new_node    

    def traversal(self):
        if self.head is None:
            print("SLL is Empty")
        else:
            temp=self.head
        while temp.next is not None:
                print(temp.rollno, end=" ")
                print(temp.name, end=" ")
                print(temp.marks, end=" ")
                temp=temp.next
        print("None") 

    def display(self):  
        temp=self.head
                         

list1=SLL()

list1.append(Node(10,"abhi",90))
list1.append(Node(20,"atharv",100))
list1.append(Node(30,"harshu",80))
list1.traversal()
           