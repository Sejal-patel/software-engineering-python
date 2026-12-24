tup = () # empty tuple
tup2 = tuple() # another way to create an empty tuple

tup3 = (1, 2, 3) # tuple with initial elements
tup4 = tuple([4, 5, 6]) # another way to create a tuple with initial elements

tup5 = (7,) # tuple with a single element
tup6 = tuple([8]) # another way to create a tuple with a single element

# packing & unpacking
tup7 = 1, 2, 3 # packing
a, b, c = tup7 # unpacking
print(a, b, c)

# nested tuples
tup8 = (1, (2, 3), 4)
x, (y, z), w = tup8
print(x, y, z, w)

# accessing tuple elements
print(tup3[0]) # first element
print(tup3[-1]) # last element
print(tup3[1:3]) # slicing

# iterating over a tuple
for item in tup3:
    print(item)

# checking if an element exists in a tuple
print(2 in tup3) # True
print(5 in tup3) # False

# tuple length
print(len(tup3)) # 3

# tuple concatenation
tup9 = tup3 + tup4
print(tup9)

# tuple repetition
tup10 = tup3 * 2
print(tup10)

# tuple membership test
print(3 in tup3) # True
print(10 not in tup3) # True

# tuple methods
print(tup3.index(2)) # index of element 2
print(tup3.count(3)) # count of element 3
# converting a tuple to a list
tup_list = list(tup3)
print(tup_list)

# converting a list to a tuple
list_tup = tuple([1, 2, 3])
print(list_tup)

# tuple immutability demonstration
try:
    tup3[0] = 10
except TypeError as e:
    print(e) # 'tuple' object does not support item assignment

# tuple deletion demonstration
try:
    del tup3[0]
except TypeError as e:
    print(e) # 'tuple' object doesn't support item deletion

print(tup)