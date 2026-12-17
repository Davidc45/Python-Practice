user = {
    'username': 'efermi', 
    'first': 'enrico',
    'last' : 'fermi'
}

for key, value in user.items():
    print(f"\nKey: {key}")
    print(f"\nValue: {value}")

print(user.items())
print(user.keys())
print(user.values())