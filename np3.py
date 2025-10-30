import numpy as np
print("\n---3. Creating Multidimensional Array ---")
my_matrix = np.array([[1,2,3],[4,5,6]])
print(f"The 2x3 matrix is \n{my_matrix}")
print(f"Element at row 1 and column 2 is {my_matrix[1,2]}")
print(f"Accessing the first column of the matrix {my_matrix[:,0]}")
print("-" *30)