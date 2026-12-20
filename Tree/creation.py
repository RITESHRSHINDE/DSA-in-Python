class node:
    def __init__(self, key):
        self.data = key
        self.left = None
        self.right = None

root = node(1)
n1 = root.left = node(2)
n2 = root.right = node(3)
n3 = root.left.left = node(4)     
print(list[n1])
