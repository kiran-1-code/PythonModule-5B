import numpy as np

r = int(input("Enter number of rows: "))
c = int(input("Enter number of columns: "))

a = []

for i in range(r):
    row = list(map(int, input().split()))
    a.append(row)

arr = np.array(a)

sorted_arr = np.sort(arr, axis=0)

print("Original array:")
print(arr)

print("Column-wise sorted array:")
print(sorted_arr)