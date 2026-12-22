class Node:
    def __init__(self,data):
        self.data = data
        self.next = None
        

class linked_list:
    def __init__(self):
        self.head = None
        

    def insert(self,data):
        new_node = Node(data)
        temp = self.head
        if self.head is None:
            self.head = new_node
            return
        while temp.next is not None:
            temp = temp.next
        temp.next = new_node

    def deleteFirst(self):
        if self.head is None:
            print("linked list is empty")
            return 
        self.head = self.head.next

    def deletelast(self):
        if self.head is None:
            print("linked list is empty")
            return 
        if self.head.next is None:
            self.head = None
            return
        
        temp = self.head
        while temp.next.next is not None:
            # print(temp.next.data ,"<----deleted node")
            temp = temp.next
        temp.next = None
        

    def display(self):
        temp = self.head
        
        
        while temp is not None:
            print(temp.data, end="-->")
            temp = temp.next
        print("None")

    


ll= linked_list()

# n = int(input("enter number of nodes : "))
# for i in range(n):
#  node = int(input("enter a data for node  : "))
ll.insert(10)
ll.insert(20)
ll.insert(30)
ll.insert(40)
ll.insert(50)
ll.insert(60)
ll.insert(70)
ll.deletelast()
# ll.deleteFirst()
ll.display()

