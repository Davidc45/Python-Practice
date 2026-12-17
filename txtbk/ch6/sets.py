# Title: Set Basics
seen = set() #{} would make an empty dict, not a set
seen.add(3)
seen.add(3) #since it's a duplicate it gets ignored
print(seen)
print(3 in seen)

a = {1,2,3}
b = {2,3,4}
print( a & b) # {2,3}  intersection
print(a | b)  #{1,2,3,4} union
print(a - b) # {1} difference

