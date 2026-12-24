

l1 = [] # empty list
l2 = list() # another way to create an empty list

l3 = [1, 2, 3] # list with initial elements
l4 = list([4, 5, 6]) # another way to create a list with initial elements

l5 = [7] * 5 # list with repeated elements
l6 = list([8] * 5) # another way to create a list with repeated elements

l7 = list(range(5)) # list created from a range of numbers
l8 = [x for x in range(5)] # list created using list comprehension
l9 = [x * 2 for x in range(5)] # list created using list comprehension with an expression

# List comprehensions with conditions will filter out elements that do not meet the condition
l10 = [x for x in range(10) if x % 2 == 0] # list created using list comprehension with a condition
l11 = [x ** 2 for x in range(10) if x % 2 != 0] # list created using list comprehension with an expression and a condition

# List comprehensions with conditional expressions will apply the expression based on the condition
l12 = [x if x % 2 == 0 else -x for x in range(10)] # list created using list comprehension with a conditional expression

