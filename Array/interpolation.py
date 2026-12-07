import numpy as np

x =[1,2,3,4,5]
y =[10,20,30,40,50]

result = np.interp(2.5, x, y)

print(result)