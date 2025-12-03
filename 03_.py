name = "Prabhat"
age = 21
price = 99.50
is_active = True

print("Name:", name)
print("Age:", age)
print("Price:",price)
print("Active:", is_active)
print("Type of 'price' :" , type(price))

print("\n---- String ----")

message = " Hello, Prabhat! Welcome to Pyhton."

print("Original", message)
print("Lower",message.lower())
print("Upper:",message.upper())
print("Stripped", message.strip())
print("Replaced:",message.replace())
print("Split:", message.split())
print("Find 'Welcome' :", message.find("Welcome"))
print("Start with ' Hello':", message.startswith("Hello"))
print("Ends with '. :",message.endswith("."))
print("Count of 'o':",message.count("o"))
print("Is alpha:","Hello".isalpha())
print("Is digit:","1234".isdigit())

print("\n---- Tuple ----")

marks = (85,90,78,90,85)

print("Marks Tuple:",marks)
print("Count of 90:",marks.count(90))
print("Index of 70:", marks.index(78))

print("\n✅ Done! You've Used variables, strings and tuple methods in one program.")