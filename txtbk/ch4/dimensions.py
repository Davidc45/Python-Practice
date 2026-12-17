dimensions = (200,50)

for dimension in dimensions:
    print(dimension)

entrees = ('spaghetti', 'pizza', 'salad', 'tacos', 'ham')
entrees = ('spaghetti', 'pizza', 'cheeseburger', 'chicken', 'ham')

for entree in entrees: 
    print(entree)

#List validation across another list
available_topping = ['mushrooms', 'olives', 'green peppers', 'pepperoni', 'pineapple', 'extra cheese']
requested = ['mushrooms', 'french fries', 'extra cheese']

for topping in requested:
    if topping in available_topping:
        print(f"Adding: {topping}")
    else:
        print(f"Sorry we don't have: {topping}")
print("pizza time!")