class node:
    def __init__  (self,data):
        self.data = data
        self.next = None

        
#creating nodes

node1 = node(10)
node2 = node(20)
node3 = node(30)
node4 = node(40)

#conneting nodes to form linked list

node1.next = node2
node2.next = node3
node3.next = node4

#printing the linked list

# current = node1
# while current is not None:
#     print(current.data, end="-->")
#     current = current.next
#     print("none")


print(current.data, end="-->")

current = node4
while  current is None:
    print(node4.data, "--> none")




