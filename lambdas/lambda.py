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