# # class Node:
# #     def __init__(self,data):
# #         self.data=data
# #         self.left=None
# #         self.right=None

# # class BST:
# #     def __init__(self):
# #         self.root=None

# #     def insert(self,data):
# #         new_node=Node(data)

# #         if self.root is None:
# #             self.root=new_node

# #         else:
# #             current=self.root
# #             if data < current.data:
# #                 if current.left is None:
# #                     current.left=new_node
# #                     return
# #                 current =current.left

# #             elif data > current.data:
# #                 if current.right is None:
# #                     current.right=new_node
# #                     return
# #                 current=current.right

# #             else:
# #                 print("Wrong Input!")


# #     def delete(self,data):

# class Node:
#     def __init__(self, data):
#         self.data = data
#         self.left = None
#         self.right = None


# class BST:
#     def __init__(self):
#         self.root = None
#         # self.count=0

#     def insert(self, data):
#         new_node = Node(data)
#         # self.count=0
#         if self.root is None:
#             self.root = new_node
            
            
#         current = self.root
        
#         while True:
            
#             if data < current.data:
#                 if current.left is None:
                    
#                     current.left = new_node
                    
#                     return
#                 current = current.left

#             elif data > current.data:
#                 if current.right is None:
                    
#                     current.right = new_node
                    
#                     return
#                 current = current.right

#             else:
#                 print("Duplicate value!")
#                 return        
#             # print("Count-->",count)
#     def min(self):
#         current=self.root

#         while current.left is not None:
#             current=current.left

#         print("Minimum-->",current.data)

#     def max(self):
#         current=self.root

#         while current.right is not None:
#             current=current.right

#         print("Maximum-->",current.data)

#     def search(self,search):
        
#         current=self.root
#         while current is not None:
#             if current.data == search:
#                 print(search,"Found")
#                 return
#             elif search < current.data:
#                 current=current.left
#             else:
#                 current=current.right

#         print(search,"not found")
#         return



#     def counts(self,root):
#         if root is None:
#             return 0
    
#         return 1+self.counts(root.left) + self.counts(root.right)

#     # def leaf(self):
#     #     current=self.root
#     #     count = 0

#     #     if current is None:
#     #         return count
#     #     while current is not None:
#     #         if current.left is None:
#     #             count += 1
#     #         else:
#     #             current = current.left

#     #         if current.right is None:
#     #             count += 1
#     #         else:
#     #             current = current.right
#     #     print(count)

        
#     def leaf_n(self, root):
#         if root is None:
#             return 0
#         if root.left is None and root.right is None:
#             return 1
#         return self.leaf_n(root.left) + self.leaf_n(root.right)

#     # Recursive Function
#     def inorder(self,root):
#         if root is None:
#             return 
        
#         self.inorder(root.left)
        
#         print(root.data)
#         self.inorder(root.right)

#     def preorder(self,root):
#         if root is None:
#             return

#         print(root.data)
#         self.preorder(root.left)
#         self.preorder(root.right)


    def postorder(self,root):
        if root is None:
            return

        self.postorder(root.left)
        self.postorder(root.right)
#         print(root.data)


#     def level(self,root):
#         if root is None:
#             return 0

#         return 1+ max(self.level(root.left), self.level(root.right))

        







# b1=BST()
# b1.insert(50)
# b1.insert(30)
# b1.insert(10)
# b1.insert(7)
# b1.insert(70)
# b1.min()
# b1.search(17)
# print("Root Node-->",b1.root.data)
# print("Left Node-->",b1.root.left.data)
# print("Right Node-->",b1.root.right.data)
# # print(b1.count)
# print("Total Count-->",b1.counts(b1.root))
# print("Leaf Node-->",b1.leaf_n(b1.root))
# print("Inorder (Ascending)-->")
# b1.inorder(b1.root)
# print("preorder-->")
# b1.preorder(b1.root)
# print("postorder-->")
# b1.postorder(b1.root)
# print("Level-->",b1.level(b1.root))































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
            return
        else:
            current=self.root
            while True:
                if data < current.data:

                    if current.left is None:
                        current.left=new_node
                        return
                    current=current.left

                elif data > current.data:

                    if current.right is None:
                        current.right=new_node
                        return
                    current=current.right

                else:
                    print("Duplicate Value")
                return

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

            if search < current.data:
                current=current.left
            else:
                current=current.right

    print(search,"Not Found")

    def counts(self,root):
        if root is None:
            return 0
    
        return  1+self.counts(root.left) + self.counts(root.right)
        

    

b1=BST()
b1.insert(50)
b1.insert(7)
b1.insert(90)
b1.insert(30)
b1.insert(10)
print(b1.root.left)
b1.min()
b1.max()
b1.search(50)
print(b1.counts(b1.root))


                
