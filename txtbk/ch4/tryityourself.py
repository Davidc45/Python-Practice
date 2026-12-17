pizzas = ['hawaiian', 'meat lover', 'pepperoni']

for pizza in pizzas: 
    print(f"I fucking love: {pizza} pizza")
print("Thank you for listening to my ted talk on pizzas")


animals = ['dogs', 'cats', 'birds']

for animal in animals: 
    print(animal)

for index in range(1,21):
    print(index)
long_list = [index for index in range(1,1000001)]

print(min(long_list))
print(max(long_list))
print(sum(long_list))

for index in range(1,21,2):
    print(index)

threes = [value * 3 for value in range(1,11)]
print(threes)

cubes = [num ** 3 for num in range(1,11)]
print(cubes)

cube = []
for num in range(1,11):
    print(num ** 3)

print(f"The first three items in this list are {long_list[:3]}")
print(f"The three middle items in this list are {long_list[499998:500001]}")
print(f"The last three items in this list are {long_list[-3:]}")

friends_pizzas = pizzas[:]
friends_pizzas.append("maui zaui")
for pizza in friends_pizzas:
    print(f"My friend likes: {pizza}")

for pizza in pizzas:
    print(f"Personally I'm more simple and like: {pizza}")