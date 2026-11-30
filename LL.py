# class Node:
#     def __init__(self,data):
#         self.data=data
#         self.next=None

# class LL:
#     def __init__(self):
#         self.head=None

#     def insert(self,new_node):
#         new_node=Node(new_node)
#         if self.head is None:
#             self.head=new_node
#         else:
#             current=self.head
#             while current.next is not None:
#                 current=current.next
#             current.next=new_node

#     def display(self):
#         if self.head is None:
#             print("Linked List is Empty")
#         else:
#             current=self.head
#             while current is not None:
#                 print(current.data)
#                 current=current.next    

# l1=LL()
# l1.insert(10)   

# l1.insert(20) 
# l1.insert(30) 
# l1.insert(40) 
# l1.display()









































class Node:
    def __init__(self,data):
        self.data=data
        self.next=None

class LL:
    def __init__(self):
        self.head=None

    def insert(self,new_node):
        
        new_node=Node(new_node)
        
        if self.head is None:
            self.head=new_node
        

        else:
            
            while self.next is None:

                self.head=self.new_node

    def display(self):
        while self.next is not None:
            self.current=self.


    