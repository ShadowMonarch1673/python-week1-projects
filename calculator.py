def add(x, y): return x + y
def subtract(x, y): return x - y
def multiply(x, y): return x * y
def divide(x, y): return x / y if y != 0 else "Error"

print("Select Operation: \n 1. Add \n 2. Subtract \n 3. Multiply \n 4. Divide \n")
choice = input("Enter choice: ")

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

if choice == "1": print(add(a, b))
elif choice == "2": print(subtract(a, b))
elif choice == "3": print(multiply(a, b))
elif choice == "4": print(divide(a, b))
else: print("Invalid input.")