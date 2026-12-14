matrix=[]
n = int(input("enter matrix row size :  "))
m = int(input("enter matrix column size : "))


for i in range(n):
    row = []
    for j in range(m):
        element = int(input("enter elements [{i}][{j}]: "))
        row.append(element)
    matrix.append(row)

for i in range(n):
    for j in range(m):
        print(matrix[i][j],end=" ")
    print()