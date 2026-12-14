
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class Queue:
    def __init__(self):
        self.front = None
        self.rear = None

    # Insert element
    def enqueue(self, data):
        new_node = Node(data)

        if self.rear is None:
            self.front = self.rear = new_node
        else:
            self.rear.next = new_node
            self.rear = new_node

        print("Element inserted:", data)

    # Delete element
    def dequeue(self):
        if self.front is None:
            print("Queue is empty")
        else:
            print("Deleted element:", self.front.data)
            self.front = self.front.next

            if self.front is None:
                self.rear = None

    # Display queue
    def display(self):
        if self.front is None:
            print("Queue is empty")
        else:
            temp = self.front

            while temp:
                print(temp.data, end=" -> ")
                temp = temp.next

            print("None")


q = Queue()

while True:
    print("\n1. Enqueue")
    print("2. Dequeue")
    print("3. Display")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        data = int(input("Enter element: "))
        q.enqueue(data)

    elif choice == 2:
        q.dequeue()

    elif choice == 3:
        q.display()

    elif choice == 4:
        break

    else:
        print("Invalid choice")
