name = "Alice"
age = 20
city = "New York"

sentence = f"{name} is {age} years old and lives in {city}."
print(sentence)

email = "  alice@example.com  "
cleaned = email.strip().lower()
print(f"Cleaned email: '{cleaned}'")

parts = "python,java,cpp,javascript".split(",")
print(f"Languages: {parts}")
print(f"Rejoined: {' | '.join(parts)}")
