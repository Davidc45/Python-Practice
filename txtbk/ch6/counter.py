# Title: Counter and defaultdict
from collections import Counter, defaultdict

print(Counter("banana")) # Counter ({'a': 3, 'n': 2, 'b': 1})

groups = defaultdict(list)  #missing key -> auto-creates an empty list 
groups["a"].append("apple")
groups["a"].append("avocado")
print(groups)

counts = defaultdict(int) # missing key -> auto creates 0
counts["x"] += 1  # no key error


d = {"apple": 5}
print("apple" in d)
print(5 in d)
print(5 in d.values())