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
                    current=current.left


                elif data > current.data:
                    if current.right is None:
                        current.right=new_node
                        return
                    current=current.right


    def min (self):
        current=self.root

        
        while current.left is not None:
            current=current.left
            
        print( current.data)


    def max(self):
        current=self.root

        while current.right is not None:
            current=current.right
        print(current.data)


    # def search(self,search):
    #     current=self.root

    #     while current is not None:
    #         if current.data == search:
            
    #             print("Found")
    #             return

    #         if search < current.data:
    #             current=current.left

    #         else:
    #             current=current.right

    # print("Not found")

    def count(self,root):
        if root is None:
            return 0

        return 1+ self.count(root.left) + self.count(root.right)


    def preorder(self,root):
        if root is None:
            return
        print(root.data)
        self.preorder(root.left)
        self.preorder(root.right)


b=BST()
b.insert(10)
b.insert(20)
b.insert(7)
b.insert(5)
print(b.root.data)
b.min()
b.max()
# b.search(7)
# print(b.count(b.root))
print(b.preorder(b.root))