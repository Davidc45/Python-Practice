# 02 - Functions

`def`, `return`, arguments, defaults, `*args`/`**kwargs`, returning tuples, mutate vs rebind, `nonlocal`, `lambda`.

## Syntax cheat

```py
def add(a, b=0):                 # b has a default value
    return a + b
add(1, b=2)                      # positional, then keyword
def bounds(nums):
    return min(nums), max(nums)  # returns ONE tuple
lo, hi = bounds(nums)            # unpack it
def f(x, items=None):            # safe "empty list" default
    if items is None:
        items = []
def outer():
    total = 0
    def helper(x):
        nonlocal total           # needed only because helper ASSIGNS total
        total += x
key=lambda pair: pair[1]         # tiny one-expression function, used for sort keys
```

Cost: calling a function is O(1) overhead plus whatever its body does. Passing a list passes a reference (O(1)), not a copy.

---

## Examples

### return vs print

```python
# Title: return gives a value back; print only shows it
# Source: PCC ch8 (greeter.py), PCC ch9 (car.py, "return print(...)")
def get_formatted_name(first, last):
    return f"{first} {last}".title()

name = get_formatted_name('jimi', 'hendrix')
print(name)                    # -> Jimi Hendrix

def shout(word):
    print(word.upper())        # shows text but returns nothing

result = shout("hi")           # the print inside runs -> HI
print(result)                  # -> None
```

### Positional and keyword arguments

```python
# Title: Keyword arguments can go in any order
# Source: PCC ch8 (pets.py)
def describe_pet(animal_type, pet_name):
    return f"{pet_name.title()} the {animal_type}"

print(describe_pet('hamster', 'harry'))                      # -> Harry the hamster
print(describe_pet(pet_name='harry', animal_type='hamster')) # -> Harry the hamster
```

### Default values and returning a dict

```python
# Title: Optional argument with a default
# Source: PCC ch8 (person.py; fixed the 'fist' key typo from the original)
def build_person(first, last, middle=''):
    if middle:                                   # '' is falsy
        return {'first': first, 'middle': middle, 'last': last}
    return {'first': first, 'last': last}

print(build_person('jimi', 'hendrix'))           # -> {'first': 'jimi', 'last': 'hendrix'}
print(build_person('john', 'hooker', 'lee'))     # -> {'first': 'john', 'middle': 'lee', 'last': 'hooker'}
```

### Returning several values (a tuple)

```python
# Title: The comma makes a tuple
# Source: stage2/function.py, stage2/test.py (min_max)
def bounds(nums):
    return min(nums), max(nums)      # O(n) + O(n)

lo, hi = bounds([4, 1, 9])           # unpack into two names
pair = bounds([4, 1, 9])             # or keep the tuple
print(lo, hi)                        # -> 1 9
print(pair)                          # -> (1, 9)
```

```python
# Title: Single-pass min and max, with an empty-list case
# Source: stage2/test.py
def min_max(nums):
    if not nums:
        return None, None
    lo = float('inf')
    hi = float('-inf')
    for num in nums:                 # O(n), one pass
        if num < lo:
            lo = num
        if num > hi:
            hi = num
    return lo, hi

print(min_max([10, 1, 9]))   # -> (1, 10)
print(min_max([7]))          # -> (7, 7)
print(min_max([]))           # -> (None, None)
```

### *args and **kwargs

```python
# Title: Collect extra arguments
# Source: PCC ch8 (pizza.py, user_profile.py)
def make_pizza(size, *toppings):           # toppings is a tuple, O(k) to build
    return f"{size}-inch with {toppings}"

print(make_pizza(16, 'pepperoni'))          # -> 16-inch with ('pepperoni',)
print(make_pizza(12, 'mushrooms', 'ham'))   # -> 12-inch with ('mushrooms', 'ham')

def build_profile(first, last, **info):     # info is a dict
    info['first'] = first
    info['last'] = last
    return info

print(build_profile('albert', 'einstein', field='physics'))
# -> {'field': 'physics', 'first': 'albert', 'last': 'einstein'}
```

### Unpacking at the call site

```python
# Title: * spreads a list, ** spreads a dict
# Source: PCC ch6 (alien.py)
def configure(username, status):
    return f"User {username} is now {status}."

data = {"username": "Coder123", "status": "Active"}
pair = ["Coder123", "Away"]
print(configure(**data))      # -> User Coder123 is now Active.
print(configure(*pair))       # -> User Coder123 is now Away.
print(max(*[3, 9, 2]))        # same as max(3, 9, 2) -> 9
```

### Functions are values

```python
# Title: Store functions in a dict, call them later
# Source: PCC ch6 (alien.py)
def say_hello():
    return "Hello!"

def say_goodbye():
    return "Goodbye!"

actions = {"greet": say_hello, "leave": say_goodbye}   # no () here
print(actions["greet"]())                              # () calls it -> Hello!
print(actions["leave"]())                              # -> Goodbye!
```

### Mutate vs rebind

```python
# Title: Changing the caller's list vs pointing at a new one
# Source: stage2/function.py, PCC ch8 (printing.py)
def mutate(nums):
    nums.append(4)          # changes the shared object; caller sees it

def rebind(nums):
    nums = [99]             # local name now points elsewhere; caller unaffected
    return nums

a = [1, 2, 3]
mutate(a)
print(a)                    # -> [1, 2, 3, 4]
print(rebind(a))            # -> [99]
print(a)                    # -> [1, 2, 3, 4]

b = [1, 2, 3]
mutate(b[:])                # pass a copy, O(n), to protect the original
print(b)                    # -> [1, 2, 3]
```

### The mutable default trap

```python
# Title: A default list is created once and shared by every call
# Source: stage2/function.py, stage2/test.py (mutable / nonmutable)
def add_bad(x, items=[]):
    items.append(x)
    return items

print(add_bad(1))     # -> [1]
print(add_bad(2))     # same list as last call -> [1, 2]

def add_good(x, items=None):
    if items is None:
        items = []    # new list on every call
    items.append(x)
    return items

print(add_good(1))    # -> [1]
print(add_good(2))    # -> [2]
```

### nonlocal

```python
# Title: Without nonlocal, assigning to the outer name fails
# Source: stage2/function.py (the comment there was on the working version; this is the broken one)
# raises: UnboundLocalError
def total_of(nums):
    total = 0
    def helper(x):
        total += x        # assignment makes total local to helper, then it reads it first
    for x in nums:
        helper(x)
    return total

total_of([1, 2, 3])
```

```python
# Title: nonlocal goes inside the helper, naming the OUTER variable
# Source: stage2/test.py (outerSum, count_evens)
def count_evens(nums):
    count = 0
    def helper(x):
        nonlocal count            # the outer variable, not the parameter x
        if x % 2 == 0:
            count += 1
    for num in nums:              # O(n)
        helper(num)
    return count

print(count_evens([1, 2, 3, 4, 5, 6]))   # -> 3
```

```python
# Title: Mutating an outer list needs no nonlocal
# Source: pattern used in LeetCode DFS helpers
def collect_evens(nums):
    result = []
    def helper(x):
        if x % 2 == 0:
            result.append(x)      # changing the list, not reassigning the name
    for num in nums:
        helper(num)
    return result

print(collect_evens([1, 2, 3, 4]))   # -> [2, 4]
```

### lambda

```python
# Title: lambda as a sort key
# Source: stage3/grid_trap.py, stage3/test.py
words = ["pear", "fig", "apple"]
print(sorted(words, key=lambda w: len(w)))            # O(n log n) -> ['fig', 'pear', 'apple']

players = [("mia", 80), ("bob", 95), ("ana", 80)]
print(sorted(players, key=lambda p: (-p[1], p[0])))   # score high to low, then name A to Z
# -> [('bob', 95), ('ana', 80), ('mia', 80)]
```

---

## Behavior and gotchas

- **print is not return** - a function with no `return` gives back `None`.
  - `x = f()` where `f` only prints leaves `x` as `None`.
  - `return print(...)` (from car.py) prints, then returns `None`.
- **return ends the function** - nothing after it in that call runs, including the rest of a loop.
- **Mutable default argument** - `def f(items=[])` makes one list when the function is defined, and every call reuses it.
  - Fix: `items=None`, then `if items is None: items = []`.
- **nonlocal** - lets a nested function reassign a variable from the enclosing function.
  - Put `nonlocal name` as the first line of the inner function, naming the outer variable (not a parameter).
  - Needed for `+=`, `=`, and so on. Not needed to read the variable, or to call methods like `.append()` on it.
  - Forgetting it gives `UnboundLocalError`.
- **Arguments are references** - the function gets the same list object, not a copy.
  - `.append()`, `.sort()`, and `nums[i] = x` inside the function change the caller's list.
  - `nums = something_else` inside the function does not.
- **Multiple returns are one tuple** - `return a, b` returns `(a, b)`.
- **Default values are fixed at def time** - this applies to any default, not just lists. Avoid defaults that depend on other variables.
- **Defaults come last** - `def f(a=1, b)` is a SyntaxError. Parameters with defaults go after the ones without.
