import numpy as np

# arr = np.array([1,2,3,4]) #1*1 array
# arr1 = np.ones((3,3)) #3*3 array
# arr2 = np.zeros((2,3)) #2*3 array
# arr3 = np.array([[1,2],[3,4]]) #2*2 array
# print(arr3)

# #array maths
# print(arr*2)
# print(np.sum(arr))
# print(np.min(arr))
# print(np.max(arr))
# print(np.mean(arr)) #Find Average
# print(int(np.sin(90)))

#matrix mul
# a = np.array([[1,2],[3,4]]) 
# b = np.array([[1,3],[2,4]])

# print(np.dot(a,b))


#array attribute
# print(arr.shape)   # dimensions of array
# print(arr.ndim)   # number of dimensions
# print(arr.dtype)  # data type
# print(arr.size)  # total elements

#indexing and slicing
# print(arr[2])   
# print(arr[1:3])

# Array Creation Shortcuts
# print(np.zeros((2,3)))  # matrix of 0s
# print(np.ones((3,3)))   # matrix of 1s
# print(np.arange(0, 10, 2)) # [0 2 4 6 8]
# print(np.linspace(0, 1, 5)) # 5 equal values between 0 and 1

# Reshaping Arrays
arr = np.array([1,2,3,4,5,6])
new_arr = arr.reshape(3,2)
print(new_arr)

