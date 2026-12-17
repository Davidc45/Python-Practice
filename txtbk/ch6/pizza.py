#Store information about a pizza being ordered
pizza = {
    'crust': 'thick',
    'toppings' : ['mushrooms', 'extra cheese']
}

#Summarize the order

print(f"You ordered a {pizza['crust']} crust pizza. In order to make the pizza ")
for topping in pizza['toppings']:
    print(f"{topping} was added")

print("And now your pizza is finished")