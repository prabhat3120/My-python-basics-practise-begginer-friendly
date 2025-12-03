# 🔹 Variables & Data Types
name = "Prabhat"
age = 21
price = 99.50
is_active = True

print("Name:", name)
print("Age:", age)
print("Price:", price)
print("Active:", is_active)
print("Type of 'price':", type(price))  # Checking data type

print("\n----- String Methods -----")
# 🔹 String Methods
message = "  Hello, Prabhat! Welcome to Python.  "

print("Original:", message)
print("Lower:", message.lower())
print("Upper:", message.upper())
print("Stripped:", message.strip())
print("Replaced:", message.replace("Python", "Coding"))
print("Split:", message.split())
print("Find 'Welcome':", message.find("Welcome"))
print("Starts with '  Hello':", message.startswith("  Hello"))
print("Ends with '.  ':", message.endswith(".  "))
print("Count of 'o':", message.count("o"))
print("Is alpha:", "Hello".isalpha())
print("Is digit:", "1234".isdigit())

print("\n----- Tuple Methods -----")
# 🔹 Tuple Methods
marks = (85, 90, 78, 90, 85)

print("Marks Tuple:", marks)
print("Count of 90:", marks.count(90))
print("Index of 78:", marks.index(78))

# 🔚 Program End
print("\n✅ Done! You've used variables, strings & tuple methods in one program.")
