# 01 - Basics and Control Flow

Numbers, operators, f-strings, `if`, `for`, `while`, `range`, `enumerate`, `break`/`continue`, truthiness.

## Syntax cheat

```py
a // b, a % b                        # floor division, remainder              O(1)
f"{name} is {age}"                   # f-string                               O(length)
for i in range(n):                   # i = 0, 1, ..., n-1                     O(n)
for i in range(n - 1, -1, -1):       # i = n-1 down to 0                      O(n)
for i, x in enumerate(nums):         # index and value together               O(n)
while left < right:                  # loop until the condition is False
if x > 0: ... elif x < 0: ... else: ...
break / continue                     # leave the loop / skip to next round
best = float('-inf')                 # "smaller than anything" starting value
a, b = b, a                          # swap                                   O(1)
```

---

## Examples

### Arithmetic operators

```python
# Title: Arithmetic operators
# Source: PCC ch2 (tryityourself.py)
print(24 / 3)        # O(1) -> 8.0
print(7 // 2)        # O(1) -> 3
print(-7 // 2)       # O(1) -> -4
print(7 % 3)         # O(1) -> 1
print(-7 % 3)        # O(1) -> 2
print(2 ** 10)       # O(log exponent) -> 1024
print(abs(-5))       # O(1) -> 5
print(0.1 + 0.2)     # O(1) -> 0.30000000000000004
```

### f-strings

```python
# Title: f-strings with expressions inside
# Source: PCC ch2 (full_name.py, tryityourself.py)
first = "ada"
last = "lovelace"
full = f"{first} {last}"                 # O(total length)
print(full)                              # -> ada lovelace
print(f"Hello {full.title()}!")          # -> Hello Ada Lovelace!
print(f"{3 + 4} items, {10 / 4} each")   # -> 7 items, 2.5 each
```

### Peel digits with % 10 and // 10

```python
# Title: Digit sum (handles negatives and 0)
# Source: stage1/arithmetics.py + stage1/pymath.py (merged)
def digit_sum(n):
    n = abs(n)                # make negatives work
    total = 0
    while n > 0:              # one round per digit: O(d), d = number of digits
        total += n % 10       # last digit
        n //= 10              # drop the last digit
    return total

print(digit_sum(-4096))       # -> 19
print(digit_sum(123))         # -> 6
print(digit_sum(0))           # -> 0
```

```python
# Title: Reverse an integer
# Source: stage1/reverse_int.py
def reverse_num(num):
    result = 0
    while num > 0:                     # O(d)
        digit = num % 10
        result = result * 10 + digit   # shift left, add the new digit
        num //= 10
    return result

print(reverse_num(123))    # -> 321
print(reverse_num(1200))   # -> 21
print(reverse_num(0))      # -> 0
```

### while with a stop condition

```python
# Title: is_prime, testing divisors up to sqrt(n)
# Source: stage1/prime.py
def is_prime(n):
    if n <= 1:
        return False
    divisor = 2
    while divisor * divisor <= n:      # O(sqrt n)
        if n % divisor == 0:
            return False               # return leaves the loop and the function
        divisor += 1
    return True

print(is_prime(2), is_prime(3), is_prime(4))   # -> True True False
print(is_prime(49), is_prime(97))              # -> False True
```

### if / elif / else

```python
# Title: FizzBuzz (check the most specific case first)
# Source: stage1/fizzbuzz.py (original counted 100 down to 1)
for num in range(1, 16):                       # O(n)
    if num % 3 == 0 and num % 5 == 0:
        print("FizzBuzz")
    elif num % 5 == 0:
        print("Buzz")
    elif num % 3 == 0:
        print("Fizz")
    else:
        print(num)
# Output:
# 1
# 2
# Fizz
# 4
# Buzz
# Fizz
# 7
# 8
# Fizz
# Buzz
# 11
# Fizz
# 13
# 14
# FizzBuzz
```

```python
# Title: Membership test inside an if
# Source: PCC ch4 (dimensions.py)
available = ['mushrooms', 'olives', 'pepperoni', 'extra cheese']
requested = ['mushrooms', 'french fries', 'extra cheese']
for topping in requested:
    if topping in available:          # O(n) per check on a list
        print(f"Adding: {topping}")
    else:
        print(f"Sorry, no {topping}")
# Output:
# Adding: mushrooms
# Sorry, no french fries
# Adding: extra cheese
```

### range

```python
# Title: range forms (end is never included)
# Source: PCC ch4 (first_numbers.py, tryityourself.py)
print(list(range(5)))           # O(n) -> [0, 1, 2, 3, 4]
print(list(range(1, 5)))        # O(n) -> [1, 2, 3, 4]
print(list(range(1, 10, 2)))    # O(n) -> [1, 3, 5, 7, 9]
print(list(range(5, 0, -1)))    # O(n) -> [5, 4, 3, 2, 1]
print(len(range(10**9)))        # O(1), nothing is built -> 1000000000
print(7 in range(10))           # O(1) for int -> True
```

### enumerate

```python
# Title: Index and value together
# Source: PCC ch3 (tryityourself.py)
names = ['dyan', 'jose', 'rick']
for i, name in enumerate(names):      # O(n)
    print(i, name)                    # use name, not names[i]
for i, name in enumerate(names, start=1):
    print(i, name)
# Output:
# 0 dyan
# 1 jose
# 2 rick
# 1 dyan
# 2 jose
# 3 rick
```

### while that drains a list

```python
# Title: Process items until the list is empty
# Source: PCC ch7 (confirmed_users.py), PCC ch8 (printing.py)
unconfirmed = ['alice', 'bryan', 'candace']
confirmed = []
while unconfirmed:                    # an empty list is falsy, so the loop stops
    user = unconfirmed.pop()          # O(1), takes from the end
    confirmed.append(user)            # O(1) amortized
print(confirmed)                      # -> ['candace', 'bryan', 'alice']
print(unconfirmed)                    # -> []
```

### break, continue, and a flag

```python
# Title: break leaves the loop, continue skips one round
# Source: PCC ch7 (mountain_poll.py) and PCC ch8 (greeter.py), rewritten without input()
nums = [3, 8, 5, -1, 7]
for x in nums:
    if x < 0:
        break             # stop everything
    if x % 2 == 0:
        continue          # skip 8, keep looping
    print(x)
# Output:
# 3
# 5
```

```python
# Title: while True with break (the "repeat until done" loop)
# Source: PCC ch8 (greeter.py), rewritten without input()
answers = ["ada", "jimi", "q", "never reached"]
i = 0
while True:
    name = answers[i]
    i += 1
    if name == 'q':
        break
    print(f"Hello, {name.title()}!")
# Output:
# Hello, Ada!
# Hello, Jimi!
```

### Truthiness

```python
# Title: What counts as False in an if
# Source: PCC ch7 (while unconfirmed_users), ch8 (if middle_name)
for value in [0, 1, "", "a", [], [0], {}, None]:
    print(repr(value), bool(value))
# Output:
# 0 False
# 1 True
# '' False
# 'a' True
# [] False
# [0] True
# {} False
# None False
```

### Comparisons, and/or, swap

```python
# Title: Chained comparison, short-circuit and/or, swap
# Source: stage1 (fizzbuzz.py uses and), stage3/test.py (swap)
i, n = 3, 5
print(0 <= i < n)               # same as 0 <= i and i < n -> True
nums = []
print(len(nums) > 0 and nums[0] == 1)   # right side never runs, no IndexError -> False
a, b = 1, 2
a, b = b, a                     # O(1)
print(a, b)                     # -> 2 1
x = None
print(x is None)                # use "is" only for None -> True
```

### Sentinels: infinity

```python
# Title: Start a running min/max with infinity
# Source: stage2/test.py (min_max), stage2/function.py (largest)
best = float('-inf')
for x in [4, -2, 9, 3]:            # O(n)
    if x > best:
        best = x
print(best)                         # -> 9
print(float('inf') > 10**100)       # -> True
```

---

## Behavior and gotchas

- **/ vs //** - `/` always gives a float; `//` gives the floor.
  - `6 / 3` is `2.0`, not `2`. Use `//` for indexes like `mid = (lo + hi) // 2`.
  - `//` rounds toward negative infinity: `-7 // 2` is `-4`, not `-3`. Use `int(-7 / 2)` to truncate toward zero.
- **% with negatives** - the result takes the sign of the right side.
  - `-7 % 3` is `2`. That's why `digit_sum` calls `abs()` first.
- **Floats are approximate** - `0.1 + 0.2 != 0.3`.
  - Avoid floats in comparisons. Use ints where possible (for example, compare `a * d == b * c` instead of `a / b == c / d`).
- **Ints have no size limit** - big numbers never overflow.
  - Arithmetic on huge ints costs more than O(1), but LeetCode-sized numbers are effectively O(1).
- **range end is exclusive** - `range(1, 5)` stops at 4.
  - To count down to 0, the end must be `-1`: `range(n - 1, -1, -1)`.
- **elif order matters** - the first true branch wins and the rest are skipped.
  - In FizzBuzz, check `% 15` (both) before `% 3` or `% 5`.
- **return inside a loop** - it ends the whole function, not just the loop.
- **Empty things are falsy** - `0`, `""`, `[]`, `{}`, `set()`, and `None` act as `False`.
  - `if nums:` means "nums is not empty".
  - Careful: `if x:` is also False when `x == 0`. Use `if x is not None:` when 0 is a valid value.
- **is vs ==** - `==` compares values; `is` checks for the same object.
  - Only use `is` with `None`: `if node is None`.
- **Short-circuit** - `and` stops at the first False, `or` stops at the first True.
  - `if i < len(nums) and nums[i] == target` is safe, because the index is only read when it's in range.
- **Don't change a list while looping over it** - removing items during `for x in nums` skips elements.
  - Loop over a copy (`for x in nums[:]`) or build a new list instead.
