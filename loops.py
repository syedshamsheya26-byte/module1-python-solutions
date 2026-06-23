print("For loop - Counting 1 to 5:")
for i in range(1, 6):
    print(i, end=" ")
print()

print("\nWhile loop - Factorial of 5:")
n = 5
fact = 1
i = 1
while i <= n:
    fact *= i
    i += 1
print(f"5! = {fact}")

print("\nNested loop - Multiplication table (1 to 5):")
for i in range(1, 6):
    for j in range(1, 6):
        print(f"{i*j:4d}", end="")
    print()
