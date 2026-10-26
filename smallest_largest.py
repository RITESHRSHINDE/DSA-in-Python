arr = [2,3,4,2,1,23,12,1123,12,3,45,867]

# smallest = arr[0]
# largest = arr[0]
# for i in range (arr):
#     if arr[i] < smallest:
#         smallest = i
#     elif arr[i] > largest:
#         largest = i
print("smallest element", min(arr))
print("largest element", max(arr))
print("sum of element", sum(arr))


element = int(input("find the element    "))

if element in (arr):
    print(element," found the element")
else:
    print(element," not found")