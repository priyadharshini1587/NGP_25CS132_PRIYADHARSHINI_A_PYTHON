# Function with return statement

def largest(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c
num1 = 45
num2 = 87
num3 = 34
result = largest(num1, num2, num3)
print("Largest number is:", result)

# Function without return statement

def check_prime(num):
    if num <= 1:
        print(num, "is not a Prime Number")
        return

    for i in range(2, num):
        if num % i == 0:
            print(num, "is not a Prime Number")
            return
        
    print(num, "is a Prime Number")
number =22
check_prime(number)

# Positional arguments

def student(name, age):
    print("Name:", name)
    print("Age:", age)
student("Alice", 20)

# Keyword arguments

def student(name, age):
    print("Name:", name)
    print("Age:", age)

student(age=20, name="Alice")

# Default arguments

def greet(name="Student"):
    print("Hello", name)
greet()
greet("Alice")

# Variable-length arguments

def add(*numbers):
    total = sum(numbers)
    print("Sum =", total)
add(10, 20)
add(10, 20, 30, 40)