import numpy as np 
print("\n---Manipulating array shapes---")
array_1d = np.arange(12)
print(f"The original array : {array_1d}")

array_2d = array_1d.reshape(3,4)
print(f"the reshaped array is : \n{array_2d}")

flattened_array= array_2d.flatten()
print(f"the flattened array : {flattened_array}")

transposed_array = array_2d.T
print(f"the transposed array is :\n {transposed_array}")

 