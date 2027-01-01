# import numpy as np

# arr = np.array([10, 20, 30, 40, 50, 60, 70])

# print("1 to 4:", arr[1:4])
# print("1 to 4:", arr[0:4])
# print("Last Three:", arr[-3:])

# print("Second Element:", arr[::2])

import numpy as np

arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])

new_arr = arr.reshape(2, 6)
print("2 × 6 Arrays \n",new_arr)

new_arr = arr.reshape(3, 4)
print("3 × 4 Arrays \n",new_arr)

print("Final Shape:", new_arr.shape)