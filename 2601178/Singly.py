class Node:
    def __init__(self, data):
        self.data = data  
        self.next = None  


class SinglyLinkedList:
    def __init__(self):
        self.head = None  

    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def insert_at_end(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return

        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def delete(self, key):
        current = self.head

       
        if current and current.data == key:
            self.head = current.next
            return

       
        prev = None
        while current and current.data != key:
            prev = current
            current = current.next

        
        if not current:
            return


        prev.next = current.next

    def search(self, key):
        current = self.head
        while current:
            if current.data == key:
                return True
            current = current.next
        return False

    def display(self):
        elements = []
        current = self.head
        while current:
            elements.append(str(current.data))
            current = current.next
        print(" -> ".join(elements) + " -> None")


if __name__ == "__main__":
    sll = SinglyLinkedList()

    sll.insert_at_end(10)
    sll.insert_at_end(20)
    sll.insert_at_end(30)
    sll.insert_at_beginning(5)

    print("Linked List:")
    sll.display()  

    print("Search 20:", sll.search(20))  #

    sll.delete(20)
    print("After deleting 20:")
    sll.display()  
