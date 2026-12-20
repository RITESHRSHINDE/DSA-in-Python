class Node:
    def __init__(self,data):
        self.data = data
        self.next = None

class linked_list:
    def __init__(self):
        self.head = None

    # node1 = Node(10)
    # node2 = Node(20)
    # node3 = Node(30)
    # node4 = Node(40)


    # node1.next = node2
    # node2.next = node3
    # node3.next = node4
    # node4.next = None



    def display(self):
        temp = self.head

        while temp is not None:
            print(temp.data, end="-->")
            temp = temp.next
        print(None)
ll= linked_list()
ll.head = Node(10)
second = Node(20)
third = Node(30)

# Connecting nodes
ll.head.next = second
second.next = third

# Display
ll.display()