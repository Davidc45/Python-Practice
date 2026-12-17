# Names and greetings
names = ["dyan", "jose", "rick", "bryan", "david"]
for i, name in enumerate(names):
    print(f"\n\tHello to: {names[i]}")

# Guest List
invited = ["yeat", "eminem", "logic"]
print(
    f"Hello {invited[0]} you are invited to dinner along with {invited[1]} and {invited[2]}"
)

print(f"We invited {invited} but {invited[2]} cannot make it")
uninvited = invited.pop()
invited.append("Tech N9ne")
print(
    f"Since {uninvited} can't make it we'll be adding {invited[-1]} so our new list is {invited}"
)


invited.insert(0, "Dyan")
invited.insert(2, "Rick")
invited.append("Josedinho")
print(
    f"Hey we found more tables that means we can update our invite list to: {invited}"
)

print("FUCK THEY CANCELLED OUR ORDER ONLY TWO PEOPLE CAN COME")
uninvited = invited.pop()
print(f"sorry {uninvited} but you cannot come to the party")
uninvited = invited.pop()
print(f"sorry {uninvited} but you cannot come to the party")
uninvited = invited.pop()
print(f"sorry {uninvited} but you cannot come to the party")
uninvited = invited.pop()
print(f"sorry {uninvited} but you cannot come to the party")
print(
    f"Great now we can only invite {invited[0]} and {invited[1]} so you know what no once can come the whole thing is canceled."
)

del invited[0]
del invited[0]

print(invited)
