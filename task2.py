import numpy as np 

A=np.array([10,20,30,40])
B=np.array([1,2,3,4])

print("Addition: ", A+B)
print("Subtraction: ", A-B)
print("Multiplication: ", A*B)
print("Division: ", A/B)
print("Power: ", A**2)
print("------------------------------------------")
print("Addition using numpy: ", np.add(A,B))
print("Subtraction using numpy: ", np.subtract(A,B))
print("Multiplication using numpy: ", np.multiply(A, B))
print("Division using numpy: ", np.divide(A, B))
print("Power using numpy: ", np.power(A, 2))