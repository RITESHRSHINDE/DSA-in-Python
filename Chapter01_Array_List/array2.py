#-----------> Algoithms <--------------
# 
# 
# 
# write an alogorithm to find and print 
# the sum and avarage of an array elements
#
#--> step1 START
# 2. initialize the array // A = [1,2,3,4,5]
# 3. diclear variables sum, avg & length
#    initilize length = len(A)
# 4. loop through element: foe each element "num" in A
#    add num to sum : sum += num
# 5. print sum 
# 6. calculate avarage : by calculating avg = sum / length
# 7. print avarage : avg
# 8. STOP


#-------> Example <--------------

A = [1,2,3,4,5,6,7]
sum = 0
avg = 0
length = len(A)
for num in A:
    sum += num
print("sum",sum)

avg = sum / length

print("avarage", avg)







