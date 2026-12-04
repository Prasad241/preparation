#  create a product management system using BST, create a node and class add [product_id, name, price] 
#  and insert, search product using price, find cheapest and expensive display in ascending order and delete
#  node by product_id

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
                    current = current.right




    def display(self,root):
        if root is None:
            return 

        self.display(root.left)
        print(root.data)
        self.display(root.right)


    def min (self,root):
        if root is None:
            return 0

        return 1+ self.min(root.left) + self.min(root.right)

    def max(self,root):
        if root is None:
            return 0

        return 1+ self.max(self.right) + self.max(root.right)
    




b1=BST()
b1.insert(10)
b1.insert(50)
b1.insert(7)
b1.insert(5)
b1.insert(20)
# print(b1.root.data)
print("Cheapest-->",b1.min(b1.root))
print("Expensive-->",b1.max(b1.root))
b1.display(b1.root)
