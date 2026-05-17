import torch

A = torch.randint(-4, 7, (3, 4))
B = torch.randint(-4, 7, (3, 4))
C = torch.randint(-4, 7, (3, 4))

print("Матриця A:")
print(A)

print("\nМатриця B:")
print(B)

print("\nМатриця C:")
print(C)

count_A = torch.sum((A > -2) & (A < 2)).item()
count_B = torch.sum((B > -2) & (B < 2)).item()
count_C = torch.sum((C > -2) & (C < 2)).item()

print("\nКількість елементів у діапазоні (-2, 2):")
print("Матриця A:", count_A)
print("Матриця B:", count_B)
print("Матриця C:", count_C)

max_count = max(count_A, count_B, count_C)

print("\nНайбільша кількість таких елементів:", max_count)

if count_A == max_count:
    print("Найбільше таких елементів у матриці A")

if count_B == max_count:
    print("Найбільше таких елементів у матриці B")

if count_C == max_count:
    print("Найбільше таких елементів у матриці C")

print("\nПерші три стовпчики матриці A:")
print(A[:, :3])

B_new = B[:, 1:]
C_new = C[:, 1:]

print("\nМатриця B після вилучення першого стовпчика:")
print(B_new)

print("\nМатриця C після вилучення першого стовпчика:")
print(C_new)