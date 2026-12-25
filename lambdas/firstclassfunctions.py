
#1. first class functions stored in variables
def say_hello(name):
    print(f"Hello, {name}!")


greet = say_hello # storing the function in a variable, which can be used to call the function later

print(greet("Alice"))

#2. first class functions passed as arguments to other functions
def execute_function(func, value):
    func(value)

execute_function(say_hello, "Bob")


# pure functions
def add(a, b):
    return a + b

print(add(2, 3)) # 5

count = 0
# impure functions
def add_with_side_effect(a):
    global count
    count += 1
    print(f"Adding {a} and {count}")
    return a + count

print(add_with_side_effect(2)) # 3

# higher-order functions (functions that take other functions as arguments or return functions)
def apply_operation(a, b, operation):
    return operation(a, b)

def operation(a, b):
    return a * b

print(apply_operation(2, 3, operation)) # 6

# imperative style example
def factorial(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

print(factorial(5)) # 120

# declarative style example
print(list(filter(lambda x: x % 2 == 0, range(10)))) # [0, 2, 4, 6, 8]