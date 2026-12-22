class Node:
    def __init__(self,data):
        self.data  = data
        self.next = None

    def insert(self,data):
            new_node = Node(data)
            self.next = new_node
    
            if self.head == None:
               self.head = new_node 




head =  Node(10)
head.next = Node(20)
head.next.next = Node(30)
head.next.next.next = Node(40)

ll = Node()
ll.insert(50)   

temp = head
while temp is not None:
    print(temp.data,end=" --->")
    temp = temp.next
print("None")



# class linked_list:
#     def __init__(self):
#         self.head = None

#     def insert(self,new_node,data):
#         new_node = Node(data)
#         self.next = None

#         if self.head == None:
#            self.head = new_node 
      

#     def display(self):
#         self.head


# ll = linked_list()
# num = int(input("Incert a node : "))
# ll.insert(num)
