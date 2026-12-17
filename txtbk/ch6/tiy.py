dyan = {'fn': 'dyan', 'ln' : 'jaime', 'age': 23,  'city': 'tustin'}

print(dyan['fn'])

print(f"{dyan['fn']} is trying very hard to honor the {dyan['ln']} legacy. However at {dyan['age']} it is a very heavy chip on her shoulder. Currently she stays at {dyan['city']}.")

terms = {'list': 'dynamic array in python', 'dictionary': 'like a hash map storing key-value pairs', 'set': 'unique set of information', 'loop': 'iterative work'}

print(f"\nA list is basically like a {terms['list']}. \nA dicitonary behaves {terms['dictionary']}.")

for term, function in terms.items():
    print(f"A {term} is {function}")

rivers = {'nile': 'egypt', 'rapids': 'USA', 'canal' : 'Panama'}

for river, area in rivers.items():
    print(f"The {area} actually has the famous {river}")

for river in rivers.keys():
    print(f"{river}")
for place in rivers.values():
    print(f"{place}")

req_poll = ['david', 'mike', 'angel', 'lourdes', 'anthony', 'adrian']
act_poll = ['david', 'angel', 'adrian']

for name in req_poll:
    if name in act_poll:
        print(f"Thank you for being responsible and taking the poll {name} I really appreciate it!")
    else:
        print(f"{name} please go take the poll right now.")


david = {
    'fn' : 'david',
    'ln': 'calderon', 
    'age': 23,
    'city': 'orange'
}

jose = {
    'fn': 'jose',
    'ln': 'martinez',
    'age': 23,
    'city': 'corona'
}

people = [dyan,david,jose]

for person in people:
    print(f"{person} ")

coco = {
    'animal': 'dog',
    'owner': 'angel',   
}

wanda = {
    'animal' : 'dog',
    'owner' : "calderon family",
}

rusty = {
    'animal': 'cat',
    'owner': 'jaime family'
}

pets = [coco, wanda, rusty]

for pet in pets:
    print(f"{pet['animal']} owned by {pet['owner']}")

rusty['age'] = 12

print(rusty)