responses = {}

#Seta flag to indicate that polling is active
polling = True

while polling:
    name = input("Enter your name: ")
    response = input("Which mountain would you like to climb someday?")
    responses[name] = response

    decision = input("would anyone else like to take this poll? y/n")
    if decision.lower() == 'n':
        polling = False

for name, response in responses.items():
    print(f"Well according to our reports \n {name} would like to climb {response}")

