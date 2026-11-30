class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class Stack:
    def __init__(self):
        self.top=None

    def push(self,new_node):
        new_node=Node(new_node)
        new_node.next=self.top
        self.top=new_node

    def pop(self):
        self.pop()

    def display(self):
        current=self.top
        while current is not None:
            print(current.data)
            current=current.next

s1=Stack()
s1.push(10)
s1.push(20)
s1.push(30)
s1.push(40)
s1.push(50)
s1.pop()
s1.display()