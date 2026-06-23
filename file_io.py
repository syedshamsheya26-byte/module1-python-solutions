with open("sample.txt", "w") as f:
    f.write("Line 1: Hello, World!\n")
    f.write("Line 2: Python File I/O\n")
    f.write("Line 3: Module 1 Complete\n")

print("Written to sample.txt. Reading it back:")

with open("sample.txt", "r") as f:
    for i, line in enumerate(f, 1):
        print(f"  {i}: {line.strip()}")
