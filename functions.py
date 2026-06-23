def is_palindrome(s):
    s = s.lower().replace(" ", "")
    return s == s[::-1]

def fibonacci(n):
    seq = []
    a, b = 0, 1
    for _ in range(n):
        seq.append(a)
        a, b = b, a + b
    return seq

text = "racecar"
print(f"'{text}' is palindrome: {is_palindrome(text)}")

n = 10
print(f"First {n} Fibonacci numbers: {fibonacci(n)}")
