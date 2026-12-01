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
#         # return new_node

#         else:
#             temp= self.root
#             while True:
#                 if data < temp.data:
#                     if temp.left is None:
#                         temp.left=new_node
#                         return
#                     temp=temp.left
#                 elif data >= temp.data:
#                     if temp.right is None:
#                         temp.right=new_node
#                         return
#                     temp=temp.right

#                 else:
#                     print("Invalid!")
#                     return

#     def search(self, data):
#         temp=self.root

#         while temp is not None:
#             if data == temp.data:
#                 return True

#             elif data < temp.data:
#                 temp=temp.left

#             else:
#                 temp=temp.right
#         return False

# # s1=Node(10)
# # print(s1.data)
# # print(s1.left)
# # print(s1.right)
# # s1.insert()

# b=BST()
# b.insert(10)
# b.insert(20)
# b.insert(30)
# b.insert(5)
# b.insert(7)
# b.search(30)
# print(b.root.data)
# print(b.root.right.data)
# print(b.root.left.data)





class Node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None

class BST:
    def __init__(self):
        self.root=None

    def insert(self,data):
        new_node=Node(data)

        if self.root is None:
            self.root=new_node

        else:
            current=self.root

            while True:
                if data < current.data:
                    if current.left is None:
                        current.left=new_node
                        return
                    current=current.left # Fixed: move to left child node

                elif data >= current.data:
                    
                    if current.right is None:
                        current.right=new_node
                        return
                    current=current.right # Fixed: move to right child node

                else:
                 print("Invalid")
                 return


b1=BST()
b1.insert(10)
b1.insert(5)
b1.insert(30)
b1.insert(40)
print(b1.root.data)
print(b1.root.left.data)
print(b1.root.right.data)


