alien_0 = {'color': 'green', 'points': 5}

print(alien_0['color'])
print(alien_0['points'])

print(alien_0.get('points'))
#alien_0['green'] will not work you cannot invoke with the value to get the key only key -> value

#Adding new entries to dictionary
alien_0['x_position'] = 0
alien_0['y_position'] = 25

#modifying a value
alien_0['color'] = 'yellow'

print(alien_0)


def say_hello():
    return "Hello!"

def say_goodbye():
    return "Goodbye!"

# Store the function names (without parentheses!) as values
actions = {
    "greet": say_hello,
    "leave": say_goodbye
}

# Invoke the function by adding () to the end of the dictionary lookup
result = actions["greet"]()
print(result)  # Outputs: Hello!

def configure_profile(username, status):
    print(f"User {username} is now {status}.")

data = {"username": "Coder123", "status": "Active"}

# Unpacks the dictionary directly into the function arguments
configure_profile(**data)