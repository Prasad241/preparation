# class Node:
#     def __init__(self,data):
#         self.data=data
#         self.left=None
#         self.right=None

# class BST:
#     def __init__(self):
#         self.root=None

#     def insert(self,data):
#         new_node=Node(data)

#         if self.root is None:
#             self.root=new_node

#         else:
#             current=self.root
#             if data < current.data:
#                 if current.left is None:
#                     current.left=new_node
#                     return
#                 current =current.left

#             elif data > current.data:
#                 if current.right is None:
#                     current.right=new_node
#                     return
#                 current=current.right

#             else:
#                 print("Wrong Input!")


#     def delete(self,data):

class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None
        self.count=0

    def insert(self, data):
        new_node = Node(data)
        self.count=0
        if self.root is None:
            self.root = new_node
            
            
        current = self.root
        
        while True:
            
            if data < current.data:
                if current.left is None:
                    
                    current.left = new_node
                    
                    return
                current = current.left

            elif data > current.data:
                if current.right is None:
                    
                    current.right = new_node
                    
                    return
                current = current.right

            else:
                print("Duplicate value!")
                return        
            # print("Count-->",count)
    def min(self):
        current=self.root

        while current.left is not None:
            current=current.left

        print("Minimum-->",current.data)

    def max(self):
        current=self.root

        while current.right is not None:
            current=current.right

        print("Maximum-->",current.data)

    def search(self,search):
        
        current=self.root
        while current is not None:
            if current.data == search:
                print(search,"Found")
                return
            elif search < current.data:
                current=current.left
            else:
                current=current.right

        print(search,"not found")
        return

    def counts(self,root):
        if root is None:
            return 0
    
        return 1+self.counts(root.left) + self.counts(root.right)

        

            










b1=BST()
b1.insert(50)
b1.insert(30)
b1.insert(10)
b1.insert(7)
b1.insert(70)
b1.min()
b1.search(17)
print("Root Node-->",b1.root.data)
print("Left Node-->",b1.root.left.data)
print("Right Node-->",b1.root.right.data)
# print(b1.count)
print(b1.counts(b1.root))
