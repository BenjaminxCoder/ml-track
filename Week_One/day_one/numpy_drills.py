import numpy as np

amounts = [250.0, 9999.99, 45.0, 8750.0, 12.50]

arr1D = np.array(amounts)
print(f'The mean is {np.mean(arr1D)}\n The max is {np.max(arr1D)}\n the min is {np.min(arr1D)}')
print(arr1D[arr1D > 1000])

norm_arr = (arr1D - np.min(arr1D)) / (np.max(arr1D) - np.min(arr1D))
print(norm_arr)