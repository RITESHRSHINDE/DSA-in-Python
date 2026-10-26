matrix = [
    [0,0,0,0],
    [0,0,0,0],
    [9,4,0,0],
    [0,6,0,0],
    [0,7,9,0]
]

zero = 0
non_zero = 0

for i in range (5):
    for j in range (4):
       if matrix[i][j]==0:
            zero = zero +1
            print("zeros",zero)
       elif matrix[i][j] != 0:
            non_zero = non_zero+1
            print("non zeros",non_zero)
if zero >= non_zero:
    print(zero, "and", non_zero)
    print("matrix is a spare matrix")
else:
    print("matrix is not a spares matrix")
