class Node:
    def __init__(self, key):
        self.data = key
        self.left = None
        self.right = None

def insert(root, key):
    # Base case: found an empty spot, create and return the new node
    if root is None:
        return Node(key)
    
    # Ignore duplicates (standard BST behavior)
    if key == root.data:
        return root
    
    # Recur down the tree
    if key < root.data:
        root.left = insert(root.left, key)
    else:
        root.right = insert(root.right, key)
        
    return root

# Helper function to print the BST in sorted order
def inorder(root):
    if root:
        inorder(root.left)
        print(root.data, end=" ")
        inorder(root.right)

# --- Example Usage ---
root = None
values = [1,2,3,4,5,6,78,9,0,2]

for val in values:
    root = insert(root, val)

inorder(root)  # Output: 20 30 40 50 60 70 80
