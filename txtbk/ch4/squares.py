squares = []
for value in range(1,11):
    squared_value = value ** 2
    squares.append(squared_value)
print(f"Unefficient way of printing squares: {squares}")


squares.clear()

for index in range(1,11):
    squares.append(index**2)

print(f"A little more efficient way of printing: {squares}")

squares.clear()

squares = [value ** 2 for value in range(1,11)]
print(squares)

doubled = [ value * 2 for value in range(1,11)]
print(doubled)