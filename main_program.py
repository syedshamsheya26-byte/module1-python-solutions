from functions import is_palindrome, fibonacci
from lists_dicts import students

def main():
    print("=== Module 1 Python Solutions ===\n")

    words = ["radar", "hello", "level", "world"]
    print("Palindrome Check:")
    for w in words:
        print(f"  {w}: {is_palindrome(w)}")

    print(f"\nFirst 15 Fibonacci numbers: {fibonacci(15)}")

    print(f"\nTotal students: {len(students)}")
    names = ", ".join(s["name"] for s in students)
    print(f"Student names: {names}")

if __name__ == "__main__":
    main()
