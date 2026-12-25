is_even = lambda x : x % 2 == 0

print(is_even(4))

# High-order functions - map, filter, reduce

def find_square(x):
    return x * x

squares = list(map(find_square, range(10)))
print(squares)

square_lambda = list(map(lambda x: x * x, range(10)))
print(square_lambda)

even_lambda = list(filter(lambda x: x % 2 == 0, range(10)))
print(even_lambda)

from functools import reduce

sum_of_squares = reduce(lambda x, y: x + y, range(1,6))
print(sum_of_squares)

# x + y => 1 + 2 = 3
#          3 + 3 = 6
#          6 + 4 = 10
#          10 + 5 = 15

# res = res + next_element in each step of reduce

nums = [23, 45, 12, 67, 34]

max_number = reduce(lambda x, y: max(x, y), nums)
max_number = reduce(lambda x, y: x if x > y else y, nums)
print(max_number)

words = ["hellow", " ", "world"]
sentence = reduce(lambda x,y: x + y, filter(lambda x: x != " ", words))
print(sentence)

