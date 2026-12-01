#Implementing Stack using List

class Stack:
    def __init__(self):

        self.x=[]

    def push(self,element):
        self.x.append(element)

    def pop(self):
        self.x.pop()

    def size(self):
        len(self.x)
        print(self.x)

    def peek(self):
        print(self.x[-1])

    def is_empty(self):
        if len(self.x) == 0:
            print("Empty Stack")
        else:
            print("Not Empty")

    def display(self):

        print(self.x)

s1=Stack()
s1.is_empty()
s1.push(10)
s1.push(20)
s1.push(30)
s1.push(40)
s1.push(50)
# s1.size()
s1.is_empty()
s1.pop()
s1.display()
s1.peek()



        