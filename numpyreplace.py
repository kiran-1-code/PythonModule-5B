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