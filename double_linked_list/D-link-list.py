
class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None

class DoublyLinkedList:
    def __init__(self):
        self.head = None

    # Insert at end
    def insert(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
        else:
            temp = self.head
            while temp.next:
                temp = temp.next

            temp.next = new_node
            new_node.prev = temp

        print("Node inserted")

    # Delete from beginning
    def delete(self):
        if self.head is None:
            print("List is empty")
        else:
            print("Deleted:", self.head.data)
            self.head = self.head.next

            if self.head is not None:
                self.head.prev = None

    # Display list
    def display(self):
        if self.head is None:
            print("List is empty")
        else:
            temp = self.head
            while temp:
                print(temp.data, end=" <-> ")
                temp = temp.next
            print("None")


dll = DoublyLinkedList()

while True:
    print("\n1. Insert")
    print("2. Delete")
    print("3. Display")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        data = int(input("Enter data: "))
        dll.insert(data)

    elif choice == 2:
        dll.delete()

    elif choice == 3:
        dll.display()

    elif choice == 4:
        break

    else:
        print("Invalid choice")
