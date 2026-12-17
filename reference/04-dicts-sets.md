# 04 - Dicts and Sets

A dict maps keys to values with O(1) average lookup. A set is a dict with only keys: unique items, O(1) average membership.

## Syntax cheat

```py
d = {}                         # empty DICT (not a set)
d[k] = v                       # add or overwrite                    O(1)
d.get(k, 0)                    # read with a fallback, no KeyError   O(1)
k in d                         # checks KEYS only                    O(1)
for k, v in d.items():         # loop over pairs                     O(n)
counts = Counter(s)            # count everything                    O(n)
groups = defaultdict(list)     # missing key -> new empty list
seen = set()                   # empty SET
seen.add(x);  x in seen        # O(1) each
a & b,  a | b,  a - b          # intersection, union, difference
max(d, key=d.get)              # KEY with the largest value          O(n)
```

---

## Dicts

### Create, read, add, change, delete

```python
# Title: Basic dict operations
# Source: PCC ch6 (alien.py, tiy.py)
alien = {'color': 'green', 'points': 5}
print(alien['color'])            # O(1) -> green
alien['x_position'] = 0          # add, O(1)
alien['color'] = 'yellow'        # overwrite, O(1)
del alien['points']              # O(1)
print(alien)                     # -> {'color': 'yellow', 'x_position': 0}
print(len(alien))                # O(1) -> 2
removed = alien.pop('x_position')    # remove and return the value, O(1)
print(removed, alien)            # -> 0 {'color': 'yellow'}
```

### get with a default

```python
# Title: .get() returns None (or your default) instead of raising
# Source: PCC ch6 (alien_nopts.py)
alien = {'color': 'green', 'speed': 'slow'}
print(alien.get('points'))          # O(1) -> None
print(alien.get('points', 0))       # -> 0
print(alien)                        # get never adds the key -> {'color': 'green', 'speed': 'slow'}
```

### Looping

```python
# Title: keys, values, items
# Source: PCC ch6 (favlang.py, user.py, tiy.py)
langs = {'jen': 'python', 'sarah': 'c', 'phil': 'python'}
for name, lang in langs.items():          # O(n), insertion order
    print(f"{name}: {lang}")
for name in langs:                        # same as langs.keys()
    print(name)
for name in sorted(langs):                # O(n log n)
    print(name)
print(list(langs.values()))
# Output:
# jen: python
# sarah: c
# phil: python
# jen
# sarah
# phil
# jen
# phil
# sarah
# ['python', 'c', 'python']
```

### in checks keys

```python
# Title: Membership on a dict looks at keys, not values
# Source: PCC ch6 (counter.py, favlang.py)
d = {"apple": 5}
print("apple" in d)             # O(1) -> True
print(5 in d)                   # 5 is a value, not a key -> False
print(5 in d.values())          # O(n) scan -> True
```

### Find a key by its value

```python
# Title: Reverse lookup is a loop, O(n)
# Source: PCC ch6 (favlang.py; the original used next(...) on a generator)
langs = {'jen': 'python', 'sarah': 'c', 'david': 'c++'}
found = None
for name, lang in langs.items():
    if lang == 'c++':
        found = name
        break
print(found)          # -> david
```

### Nesting

```python
# Title: Dict of dicts, list of dicts, dict holding a list
# Source: PCC ch6 (many_users.py, aliens.py, pizza.py)
users = {
    'aeinstein': {'first': 'albert', 'location': 'princeton'},
    'mcurie': {'first': 'marie', 'location': 'paris'},
}
for username, info in users.items():
    print(username, info['first'].title(), info['location'])

aliens = [{'color': 'green', 'points': 5} for _ in range(3)]   # 3 separate dicts
aliens[0]['color'] = 'yellow'
print([a['color'] for a in aliens])

pizza = {'crust': 'thick', 'toppings': ['mushrooms', 'extra cheese']}
pizza['toppings'].append('olives')
print(pizza['toppings'])
# Output:
# aeinstein Albert princeton
# mcurie Marie paris
# ['yellow', 'green', 'green']
# ['mushrooms', 'extra cheese', 'olives']
```

### Counting: three ways

```python
# Title: Character frequency with .get, defaultdict(int), Counter
# Source: stage4/test.py, PCC ch6 (counter.py)
from collections import defaultdict, Counter

def freq_get(s):
    seen = {}
    for ch in s:                              # O(n)
        seen[ch] = seen.get(ch, 0) + 1
    return seen

def freq_default(s):
    seen = defaultdict(int)                   # missing key starts at 0
    for ch in s:
        seen[ch] += 1
    return seen

s = "banana"
print(freq_get(s))           # -> {'b': 1, 'a': 3, 'n': 2}
print(freq_default(s))       # -> defaultdict(<class 'int'>, {'b': 1, 'a': 3, 'n': 2})
print(Counter(s))            # O(n), printed most common first -> Counter({'a': 3, 'n': 2, 'b': 1})
print(freq_get(s) == freq_default(s) == Counter(s))   # -> True
```

### The KeyError and its fixes

```python
# Title: d[k] += 1 on a missing key
# Source: stage4/test.py
# raises: KeyError
d = {"a": 1}
d["z"] += 1         # reads d["z"] first, and it doesn't exist
```

```python
# Title: Three fixes for counting into a plain dict
# Source: stage4/test.py
d = {"a": 1}
k = "z"
if k in d:                  # fix 1: check first
    d[k] += 1
else:
    d[k] = 1
d["y"] = d.get("y", 0) + 1  # fix 2: .get with default 0
print(d)                    # -> {'a': 1, 'z': 1, 'y': 1}
# fix 3: use defaultdict(int) or Counter from the start (see above)
```

### defaultdict(list) for grouping

```python
# Title: Group words by first letter
# Source: stage4/test.py (organize), PCC ch6 (counter.py)
from collections import defaultdict

def group_by_first(words):
    groups = defaultdict(list)                 # missing key gives a new []
    for word in words:                         # O(n)
        groups[word[0]].append(word)
    return groups

groups = group_by_first(["apple", "avocado", "banana", "blueberry", "cherry"])
print(dict(groups))
# -> {'a': ['apple', 'avocado'], 'b': ['banana', 'blueberry'], 'c': ['cherry']}
```

```python
# Title: Reading a missing key from a defaultdict CREATES it
# Source: gotcha from stage4 practice
from collections import defaultdict
groups = defaultdict(list)
print(groups["zzz"])          # looks harmless -> []
print(dict(groups))           # but now the key exists -> {'zzz': []}
print("yyy" in groups)        # "in" does not create keys -> False
print(groups.get("yyy"))      # .get does not create keys either -> None
```

### Counter details

```python
# Title: First non-repeating character (Counter keeps insertion order)
# Source: stage4/test.py (unique_char)
from collections import Counter

def first_unique(s):
    counts = Counter(s)            # O(n)
    for ch in counts:              # loops in first-seen order, NOT the printed order
        if counts[ch] == 1:
            return ch
    return None

print(first_unique("leetcode"))    # -> l
print(first_unique("panama"))      # -> p
print(first_unique("aabb"))        # -> None
print(first_unique(""))            # -> None
```

```python
# Title: most_common, missing keys, and printed order vs loop order
# Source: built-ins-drill1, stage4/test.py
from collections import Counter
c = Counter("banana")
print(c.most_common(1))      # O(n log n), or O(n log k) for k items -> [('a', 3)]
print(c["z"])                # missing key gives 0, no KeyError, not added -> 0
print(list(c))               # loop order is first-seen -> ['b', 'a', 'n']
print(c)                     # print order is by count -> Counter({'a': 3, 'n': 2, 'b': 1})
```

### Max by value

```python
# Title: max(d, key=d.get) returns the KEY
# Source: built-ins-drill1 #4
scores = {"ana": 82, "ben": 95, "cy": 70}
best = max(scores, key=scores.get)      # O(n)
print(best)                             # -> ben
print(scores[best])                     # -> 95
print(max(scores))                      # without key: largest KEY alphabetically -> cy
print(max(scores.values()))             # largest value itself -> 95
```

### value to index map

```python
# Title: Remember where you saw each value (Two Sum pattern)
# Source: dict lookup practice, stage4
def two_sum(nums, target):
    index_of = {}                         # value: index
    for i, x in enumerate(nums):          # O(n) total
        need = target - x
        if need in index_of:              # O(1)
            return [index_of[need], i]
        index_of[x] = i
    return []

print(two_sum([2, 7, 11, 15], 9))     # -> [0, 1]
print(two_sum([3, 2, 4], 6))          # -> [1, 2]
```

### Hashable keys

```python
# Title: Keys must be unchangeable: tuples yes, lists no
# Source: PCC ch6 (hashable-keys.py)
d = {}
d[(1, 2)] = "ok"                          # tuple key
try:
    d[[1, 2]] = "nope"
except TypeError as e:
    print(type(e).__name__)               # -> TypeError
key = tuple(sorted("cab"))                # O(k log k): convert first, then use
print(key)                                # -> ('a', 'b', 'c')
```

```python
# Title: Group anagrams with a sorted-tuple key
# Source: PCC ch6 (hashable-keys.py) applied
from collections import defaultdict
groups = defaultdict(list)
for word in ["eat", "tea", "tan", "ate", "nat"]:   # O(n * k log k)
    groups[tuple(sorted(word))].append(word)
print(list(groups.values()))     # -> [['eat', 'tea', 'ate'], ['tan', 'nat']]
```

## Sets

```python
# Title: Set basics; {} is a dict
# Source: PCC ch6 (sets.py)
seen = set()                  # {} would be an empty dict
seen.add(3)                   # O(1)
seen.add(3)                   # duplicate, ignored
print(seen)                   # -> {3}
print(3 in seen)              # O(1) -> True
seen.discard(99)              # no error if missing
print(type({}).__name__, type(set()).__name__)   # -> dict set
```

```python
# Title: Set operations
# Source: PCC ch6 (sets.py)
a = {1, 2, 3}
b = {2, 3, 4}
print(a & b)       # intersection, O(min(len a, len b)) -> {2, 3}
print(a | b)       # union, O(len a + len b) -> {1, 2, 3, 4}
print(a - b)       # difference, O(len a) -> {1}
print(a ^ b)       # in one but not both -> {1, 4}
print({1, 2} <= a) # subset -> True
```

```python
# Title: Values in both lists; has duplicates
# Source: stage4/test.py (common), built-ins-drill1 #1
def common(a, b):
    return set(a) & set(b)            # O(len a + len b)

print(common([1, 2, 2, 3, 4], [2, 2, 4, 6]))   # duplicates collapse -> {2, 4}

nums = [4, 1, 3, 1, 5]
print(len(set(nums)) < len(nums))     # O(n) -> True
```

```python
# Title: The seen-set pattern
# Source: stage4 practice
def first_repeat(nums):
    seen = set()
    for x in nums:             # O(n)
        if x in seen:          # O(1)
            return x
        seen.add(x)
    return None

print(first_repeat([3, 1, 4, 1, 5]))   # -> 1
print(first_repeat([1, 2, 3]))         # -> None
```

---

## Behavior and gotchas

- **d[k] on a missing key** - raises `KeyError`, and so does `d[k] += 1`.
  - Fix with `if k in d`, `d.get(k, 0) + 1`, or `defaultdict(int)` / `Counter`.
- **defaultdict creates keys on a plain read** - `groups[k]` adds `k` even if you only looked.
  - This can change `len(groups)` or add empty entries. Use `k in groups` or `groups.get(k)` to peek.
- **in on a dict checks keys** - `5 in d` ignores values. `5 in d.values()` is an O(n) scan.
- **{} is an empty dict** - an empty set is `set()`. `{1, 2}` with items is a set.
- **Dicts keep insertion order** - looping goes in the order keys were first added. Overwriting a value keeps the key's position.
- **Counter: print order vs loop order** - printing shows most common first, but looping and `list(c)` go in first-seen order.
  - `c[missing]` gives `0` and does not add the key.
- **max(d, key=d.get) returns the key** - not the value. Plain `max(d)` compares keys.
- **Keys must be hashable** - ints, strings, and tuples work. Lists, sets, and dicts don't (`TypeError`).
  - Convert first: `tuple(sorted(word))`, `tuple(row)`.
- **Sets have no order and no index** - `s[0]` is a `TypeError`. Use `sorted(s)` if you need an order.
- **Don't add or remove keys while looping over a dict** - that raises `RuntimeError`. Loop over `list(d)` instead.
- **O(1) is the average case** - lookups are O(1) on average and O(n) in rare worst cases. LeetCode treats them as O(1).
