
queue = [1,2,3,45,6]

def enqueue():
    n = int(input("Enter element: "))
    queue.append(n)
    print("Element inserted")

def dequeue():
    if len(queue) == 0:
        print("Queue is empty")
    else:
        print("Deleted element:", queue.pop(0))

def display():
    print("Queue:", queue)

while True:
    print("\n1. Enqueue")
    print("2. Dequeue")
    print("3. Display")
    print("4. Exit")

    ch = int(input("Enter your choice: "))

    if ch == 1:
        enqueue()
    elif ch == 2:
        dequeue()
    elif ch == 3:
        display()
    elif ch == 4:
        break
    else:
        print("Invalid choice")

    