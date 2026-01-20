numbers = [1, 2, 3, 4, 5, 6, 8, 10]

countEven = len(list(filter(lambda x: x % 2 == 0, numbers)))

print(countEven)