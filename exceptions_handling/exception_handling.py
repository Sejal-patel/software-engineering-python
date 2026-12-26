# print(10/0) # ZeroDivisionError: division by zero

try:
    print(10/0)
except ZeroDivisionError:
    print("Cannot divide by zero")

