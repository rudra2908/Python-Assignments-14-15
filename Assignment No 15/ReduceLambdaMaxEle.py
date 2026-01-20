from functools import reduce

numbers = [10, 25, 5, 40, 30]

maximum = reduce(lambda x, y: x if x > y else y, numbers)

print(maximum)
