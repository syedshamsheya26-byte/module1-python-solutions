def divide_numbers(a, b):
    try:
        result = a / b
        print(f"{a} / {b} = {result}")
    except ZeroDivisionError:
        print(f"Error: Cannot divide {a} by zero!")
    except TypeError as e:
        print(f"Type Error: {e}")
    finally:
        print("Division attempt completed.\n")

divide_numbers(10, 2)
divide_numbers(10, 0)
divide_numbers(10, "a")
