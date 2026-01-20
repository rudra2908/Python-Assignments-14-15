from functools import reduce

numbers = [10, 25, 5, 40, 30]

minimum = reduce(lambda x, y: x if x < y else y, numbers)

print(minimum)