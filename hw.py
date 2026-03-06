import numpy as np

arr=np.array([0,1,2,3,4,5,6,7,8,9])

arr[arr % 2 == 1] = 0

arr2=np.array([[0,1,2,3,4],
               [5,6,7,8,9]])

for i in arr:
    print(i)

print("Sum: ",np.sum(arr))