import numpy as np


rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))

elements = []
print("Enter the elements row by row:")
for i in range(rows):
    row = list(map(int, input(f"Row {i + 1}: ").split()))
    if len(row) != cols:
        print(f"Please enter exactly {cols} elements.")
        exit()
    elements.append(row)


arr = np.array(elements)

print("\nPairs whose sum is 10:")
for i1 in range(rows):
    for j1 in range(cols):
        for i2 in range(rows):
            for j2 in range(cols):
                if (i1, j1) < (i2, j2):  # to avoid duplicates
                    if arr[i1, j1] + arr[i2, j2] == 10:
                        print(f"{arr[i1, j1]} (arr[{i1},{j1}] + arr[{i2},{j2}]) = 10")
