import numpy as np

array1D = np.arange(1,11)
array2D = np.arange(1,10).reshape(3,3)
array_list = np.array([10,20,30,40,50])

print("1D Array :")
print(array1D.shape)
print(type(array1D))
print("-----------------------")
print("2D Array :")
print(array2D.shape)
print(type(array2D))
print("-----------------------")
print("Array List :")
print(array_list.shape)
print(type(array_list))
print("-----------------------")