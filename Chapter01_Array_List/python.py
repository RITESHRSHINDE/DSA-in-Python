# matrix = [
#     [1,2,3,4],
#     [5,6,7,8],
#     [9,0,0,0]
# ]
# for i in range (4):
#     for j in range (3):
#         print(i,j)


arr = [10, 20, 30, 40, 50, 60]

mid = len(arr) // 2

left = arr[:mid]
right = arr[mid:]

print(mid)
print(left)
print(right)

