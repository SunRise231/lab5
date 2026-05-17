import torch

A = torch.randint(-4, 7, (3, 4))
B = torch.randint(-4, 7, (3, 4))
C = torch.randint(-4, 7, (3, 4))

print("Початкова матриця A:")
print(A)

print("\nПочаткова матриця B:")
print(B)

print("\nПочаткова матриця C:")
print(C)

A_rows_sorted = torch.sort(A, dim=1).values
B_rows_sorted = torch.sort(B, dim=1).values
C_rows_sorted = torch.sort(C, dim=1).values

print("\nМатриця A, відсортована по рядках:")
print(A_rows_sorted)

print("\nМатриця B, відсортована по рядках:")
print(B_rows_sorted)

print("\nМатриця C, відсортована по рядках:")
print(C_rows_sorted)

A_columns_sorted = torch.sort(A, dim=0).values
B_columns_sorted = torch.sort(B, dim=0).values
C_columns_sorted = torch.sort(C, dim=0).values

print("\nМатриця A, відсортована по стовпчиках:")
print(A_columns_sorted)

print("\nМатриця B, відсортована по стовпчиках:")
print(B_columns_sorted)

print("\nМатриця C, відсортована по стовпчиках:")
print(C_columns_sorted)