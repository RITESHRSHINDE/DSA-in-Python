



class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


# Creating nodes
node1 = Node(10)
node2 = Node(20)
node3 = Node(30)
node4 = Node(40)
node5 = Node(50)


# Connecting nodes
node1.next = node2
node2.next = node3
node3.next = node4
node4.next = node5


# Printing the list
current = node1

while current:
    print(current.data, end=" --> ")
    current = current.next

print("None")
