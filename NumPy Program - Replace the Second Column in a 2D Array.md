# NumPy Program: Replace the Second Column in a 2D Array

## 🎯 Aim
To write a **NumPy** program that deletes the second column from a given 2D array and inserts a new column at the same position.

## 🧠 Algorithm
1. **Import NumPy**: Start by importing the NumPy library.
2. **Get Input**: Get a 2D NumPy array and a new column (as another array) from the user.
3. **Delete Column**: Use `np.delete()` to remove the second column (index 1) from the original array.
4. **Insert Column**: Use `np.insert()` to insert the new column at the second column's original position.
5. **Display Result**: Print the updated array with the replaced column.

## 🧾 Program
```
import numpy as np

r = int(input("Enter number of rows: "))
c = int(input("Enter number of columns: "))

a = []

for i in range(r):
    row = list(map(int, input().split()))
    a.append(row)

arr = np.array(a)

new_col = list(map(int, input("Enter new column elements: ").split()))
new_col = np.array(new_col).reshape(r, 1)

deleted = np.delete(arr, 1, axis=1)

result = np.insert(deleted, 1, new_col, axis=1)

print("Original array:")
print(arr)

print("Updated array:")
print(result)
```

## Output
<img width="400" height="400" alt="pym5q3" src="https://github.com/user-attachments/assets/caf1f9b2-b631-4b6a-a70f-2427389cd79b" />

## Result
