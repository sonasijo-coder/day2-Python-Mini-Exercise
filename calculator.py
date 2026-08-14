def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: Division by zero is not allowed."
    return a / b

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("Select operation:")
print("1. Add")
print("2. Subtract")
print("3. Multiply")  
print("4. Divide")
choice = input("Enter choice (1/2/3/4): ")

if choice == '1':
    print(f"{num1} + {num2} = {add(num1, num2)}")
elif choice == '2':
    print(f"{num1} - {num2} = {subtract(num1, num2)}")
elif choice == '3':
    print(f"{num1} * {num2} = {multiply(num1, num2)}")
elif choice == '4':
    print(f"{num1} / {num2} = {divide(num1, num2)}")
else:
    print("Invalid choice.")


# def add(a, b): : add function create cheyyunnu. a, b ennivayude sum return cheyyunnu.
# def subtract(a, b): : subtract function create cheyyunnu. a, b ennivayude difference return cheyyunnu.
# def multiply(a, b): : multiply function create cheyyunnu. a, b ennivayude product return cheyyunnu.
# def divide(a, b): : divide function create cheyyunnu. a, b ennivayude quotient return cheyyunnu. b 0 aanenkil error message return cheyyunnu.
# num1 = float(input("Enter first number: ")) : user input kondu first number float typeil convert cheyyunnu.
# num2 = float(input("Enter second number: ")) : user input kondu second number float typeil convert cheyyunnu.
# print("Select operation:") : userinu operation select cheyyan prompt cheyyunnu.
# print("1. Add") : addition operation select cheyyan option kodukkunnu.
# print("2. Subtract") : subtraction operation select cheyyan option kodukkunnu.
# print("3. Multiply") : multiplication operation select cheyyan option kodukkunnu.
# print("4. Divide") : division operation select cheyyan option kodukkunnu. 
# choice = input("Enter choice (1/2/3/4): ") : user input kondu operation select cheyyunnu.
# if choice == '1': : addition operation select cheyyunnu.  
# elif choice == '2': : subtraction operation select cheyyunnu.
# elif choice == '3': : multiplication operation select cheyyunnu.
# elif choice == '4': : division operation select cheyyunnu.  
# else: : invalid choice select cheyyunnu.
