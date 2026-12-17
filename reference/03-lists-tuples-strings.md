# 03 - Lists, Tuples, Strings

Lists are resizable arrays. Tuples are fixed lists. Strings are fixed sequences of characters.

## Syntax cheat

```py
nums = [3, 1, 2]                       # list
nums.append(x)       nums.pop()        # add/remove at end          O(1)
nums[i]   nums[-1]                     # read by index / last item   O(1)
nums[i:j]  nums[::-1]                  # slice (makes a COPY)        O(k)
sorted(nums)   nums.sort()             # new list / in place, returns None   O(n log n)
sorted(pairs, key=lambda p: (-p[1], p[0]))
[x * x for x in nums if x > 0]         # comprehension               O(n)
grid = [[0] * cols for _ in range(rows)]   # 2D grid, separate rows
"".join(chars)   s.split()             # list <-> string             O(n)
list(s)                                # string -> list of chars     O(n)
ord('a')  chr(97)                      # char <-> number             O(1)
```

---

## Lists

### Indexing

```python
# Title: Positive and negative indexes
# Source: PCC ch3 (bicycles.py)
bicycles = ['trek', 'cannondale', 'redline', 'specialized']
print(bicycles[0])        # O(1) -> trek
print(bicycles[-1])       # O(1), last item -> specialized
print(bicycles[-2])       # O(1) -> redline
print(len(bicycles))      # O(1) -> 4
```

### Adding, changing, removing

```python
# Title: append, insert, pop, del, remove
# Source: PCC ch3 (motorcycles.py, tryityourself.py)
guests = ['yeat', 'eminem', 'logic']
guests[0] = 'dyan'              # O(1)
guests.append('tech n9ne')      # O(1) amortized
guests.insert(0, 'rick')        # O(n), shifts everything right
print(guests)                   # -> ['rick', 'dyan', 'eminem', 'logic', 'tech n9ne']
last = guests.pop()             # O(1), from the end
first = guests.pop(0)           # O(n), shifts everything left
print(last, first)              # -> tech n9ne rick
del guests[0]                   # O(n)
guests.remove('logic')          # O(n): search, then shift
print(guests)                   # -> ['eminem']
```

### Searching

```python
# Title: in, index, count
# Source: PCC ch4 (dimensions.py), PCC ch6 (tiy.py)
nums = [5, 3, 8, 3]
print(8 in nums)            # O(n) -> True
print(nums.index(3))        # O(n), first match -> 1
print(nums.count(3))        # O(n) -> 2
print(10 in nums)           # O(n) -> False
```

### min, max, sum

```python
# Title: Built-ins over a list
# Source: PCC ch4 (first_numbers.py, tryityourself.py; the original called them without print)
digits = [1, 2, 3, 4, 5, 6, 7, 8, 9, 0]
print(min(digits))          # O(n) -> 0
print(max(digits))          # O(n) -> 9
print(sum(digits))          # O(n) -> 45
print(sum(range(1, 1000001)))   # -> 500000500000
```

### sort vs sorted

```python
# Title: sorted() returns a new list; .sort() returns None
# Source: PCC ch3 (cars.py), stage3/grid_trap.py
nums = [3, 1, 2]
new = sorted(nums)          # O(n log n), nums unchanged
print(new, nums)            # -> [1, 2, 3] [3, 1, 2]
print(nums.sort())          # sorts in place, returns None -> None
print(nums)                 # -> [1, 2, 3]
nums.sort(reverse=True)     # O(n log n)
print(nums)                 # -> [3, 2, 1]
nums.reverse()              # O(n), also returns None
print(nums)                 # -> [1, 2, 3]
```

```python
# Title: Sort with a key, and by two fields
# Source: stage3/grid_trap.py, stage3/test.py
words = ["pear", "fig", "apple"]
print(sorted(words))                          # A to Z -> ['apple', 'fig', 'pear']
print(sorted(words, reverse=True))            # -> ['pear', 'fig', 'apple']
print(sorted(words, key=len))                 # shortest first -> ['fig', 'pear', 'apple']

players = [("mia", 80), ("bob", 95), ("ana", 80), ("zed", 95), ("cal", 70)]
print(sorted(players, key=lambda p: (-p[1], p[0])))
# -> [('bob', 95), ('zed', 95), ('ana', 80), ('mia', 80), ('cal', 70)]
```

### Slicing

```python
# Title: Slices are [start:stop:step]; stop is excluded
# Source: PCC ch4 (slice.py, tryityourself.py)
players = ['charles', 'martina', 'michael', 'florence', 'eli']
print(players[0:3])     # O(k), k = slice length -> ['charles', 'martina', 'michael']
print(players[:3])      # same as [0:3] -> ['charles', 'martina', 'michael']
print(players[2:])      # -> ['michael', 'florence', 'eli']
print(players[-3:])     # last three -> ['michael', 'florence', 'eli']
print(players[::2])     # every second item -> ['charles', 'michael', 'eli']
print(players[::-1])    # reversed copy, O(n) -> ['eli', 'florence', 'michael', 'martina', 'charles']
print([players[0:3]])   # extra brackets make a nested list -> [['charles', 'martina', 'michael']]
```

### Copy vs alias

```python
# Title: [:] makes a copy; = only adds a second name
# Source: PCC ch4 (foods.py, tryityourself.py)
my_foods = ['pizza', 'falafel']
copy = my_foods[:]          # O(n), a new list
alias = my_foods            # O(1), the SAME list
my_foods.append('cake')
print(copy)                 # -> ['pizza', 'falafel']
print(alias)                # -> ['pizza', 'falafel', 'cake']
```

### Comprehensions

```python
# Title: Build a list in one line
# Source: PCC ch4 (squares.py, tryityourself.py)
squares = []
for value in range(1, 6):          # loop version
    squares.append(value ** 2)
print(squares)                     # -> [1, 4, 9, 16, 25]

squares = [value ** 2 for value in range(1, 6)]     # O(n), same result
print(squares)                                      # -> [1, 4, 9, 16, 25]

evens = [x for x in range(10) if x % 2 == 0]        # with a filter
print(evens)                                        # -> [0, 2, 4, 6, 8]
```

### Two pointers

```python
# Title: Reverse in place with left and right indexes
# Source: stage3/test.py
def reverse_in_place(nums):
    left = 0
    right = len(nums) - 1
    while left < right:                                     # O(n), O(1) extra space
        nums[left], nums[right] = nums[right], nums[left]
        left += 1
        right -= 1

a, b, c, d = [1, 2, 3, 4, 5], [1, 2, 3, 4], [7], []
for lst in (a, b, c, d):
    reverse_in_place(lst)
print(a, b, c, d)        # -> [5, 4, 3, 2, 1] [4, 3, 2, 1] [7] []
```

### 2D grids

```python
# Title: Build a grid with separate rows
# Source: stage3/grid_trap.py, stage3/test.py
bad = [[0] * 3] * 2                    # ONE row, listed twice
good = [[0] * 3 for _ in range(2)]     # O(rows * cols), two separate rows
bad[0][0] = 99
good[0][0] = 99
print(bad)                             # -> [[99, 0, 0], [99, 0, 0]]
print(good)                            # -> [[99, 0, 0], [0, 0, 0]]
```

```python
# Title: Walk a grid by row and column
# Source: stage3/test.py (3x4 grid), built-ins-drill1 #5
grid = [[1, 2, 3], [4, 5, 6]]
rows = len(grid)
cols = len(grid[0])
for r in range(rows):                     # O(rows * cols)
    for c in range(cols):
        print(grid[r][c], end=" ")
    print()
transposed = [list(col) for col in zip(*grid)]   # O(rows * cols)
print(transposed)
# Output:
# 1 2 3
# 4 5 6
# [[1, 4], [2, 5], [3, 6]]
```

## Tuples

```python
# Title: Tuples are fixed; unpacking; one-item tuple
# Source: PCC ch4 (dimensions.py), stage2/function.py
dims = (200, 50)
width, height = dims                    # unpacking, O(1)
print(width, height)                    # -> 200 50
try:
    dims[0] = 250
except TypeError as e:
    print(type(e).__name__)             # tuples can't change -> TypeError
dims = (400, 100)                       # but the name can point at a new tuple
print(dims)                             # -> (400, 100)
print(type((5,)).__name__, type((5)).__name__)   # the comma makes the tuple -> tuple int
```

## Strings

### Common methods

```python
# Title: Case, strip, prefix/suffix
# Source: PCC ch2 (name.py, full_name.py, tryityourself.py)
name = " Dyan Jaime "
print(repr(name.strip()))         # O(n) -> 'Dyan Jaime'
print(repr(name.lstrip()))        # -> 'Dyan Jaime '
print(name.strip().lower())       # O(n) -> dyan jaime
print(name.strip().upper())       # -> DYAN JAIME
print("ada lovelace".title())     # -> Ada Lovelace
print("https://nostarch.com".removeprefix("https://"))   # O(n) -> nostarch.com
print("notes.txt".removesuffix(".txt"))                  # -> notes
print("hello".startswith("he"), "hello".endswith("lo"))  # -> True True
```

```python
# Title: Character tests
# Source: stage3/test.py (isalnum), built-ins-drill1 #2 and #8
print("a1".isalnum(), "a!".isalnum())     # O(n) -> True False
print("123".isdigit(), "7x".isdigit())    # -> True False
print("abc".isalpha(), "A".isupper())     # -> True True
print("Hello".find("l"), "Hello".find("z"))   # O(n), -1 if missing -> 2 -1
```

### Strings can't change: list, edit, join

```python
# Title: Edit a string by going through a list
# Source: stage3/grid_trap.py, stage3/test.py (swap_ends)
s = "hello"
chars = list(s)                    # O(n)
chars[0] = "H"                     # O(1) on the list
print("".join(chars))              # O(n) -> Hello
print(",".join(chars))             # -> H,e,l,l,o

def swap_ends(s):
    if not s:
        return s
    chars = list(s)
    chars[0], chars[-1] = chars[-1], chars[0]
    return "".join(chars)

print(swap_ends("hello"))          # -> oellh
print(swap_ends("a"))              # -> a
print(repr(swap_ends("")))         # -> ''
```

### split and join

```python
# Title: Reverse the words in a sentence
# Source: stage3/test.py (reverse_words)
def reverse_words(sentence):
    words = sentence.split()           # O(n); no argument splits on any whitespace
    return " ".join(words[::-1])       # O(n)

print(reverse_words("the sky is blue"))     # -> blue is sky the
print(reverse_words("  hello   world  "))   # -> world hello
print(repr(reverse_words("")))              # -> ''
print("a,b,,c".split(","))                  # with an argument, empty pieces stay -> ['a', 'b', '', 'c']
```

### Palindrome with cleanup

```python
# Title: Keep only letters/digits, lowercase, compare with the reverse
# Source: stage3/test.py (is_palindrome)
def is_palindrome(s):
    clean = [ch.lower() for ch in s if ch.isalnum()]   # O(n)
    return clean == clean[::-1]                        # O(n)

print(is_palindrome("A man, a plan, a canal: Panama"))   # -> True
print(is_palindrome("race a car"))                       # -> False
print(is_palindrome(" "))                                # -> True
print(is_palindrome("0P"))                               # -> False
```

### Characters as numbers

```python
# Title: ord and chr for the 26 letters
# Source: stage3/grid_trap.py
print(ord('a'), ord('z'))            # O(1) -> 97 122
print(chr(5 + ord('a')))             # index 5 is 'f' -> f
print(ord('c') - ord('a'))           # letter's index 0 to 25 -> 2
counts = [0] * 26
for ch in "banana":
    counts[ord(ch) - ord('a')] += 1  # O(n), array instead of dict
print(counts[:3])                    # a, b, c -> [3, 1, 0]
```

### Building a string in a loop

```python
# Title: Collect pieces in a list, join once
# Source: stage3/test.py (join pattern)
parts = []
for i in range(5):
    parts.append(str(i))         # O(1) each
result = "-".join(parts)         # O(total length), once
print(result)                    # -> 0-1-2-3-4
```

---

## Behavior and gotchas

- **sort() and reverse() return None** - they change the list in place.
  - `nums = nums.sort()` sets `nums` to `None`. Use `nums.sort()` alone, or `nums = sorted(nums)`.
- **[[0] * n] * m shares one row** - the outer `*` copies the reference, not the row.
  - Changing one cell changes that column in every row. Use `[[0] * n for _ in range(m)]`.
  - `[0] * n` alone is fine, because ints can't be changed in place.
- **Slicing copies** - `nums[i:j]` builds a new list in O(k).
  - A slice inside a loop or a recursive call adds up to O(n^2). Pass indexes (`lo`, `hi`) instead.
  - The copy is shallow: a slice of a grid copies the row references, not the rows.
- **= does not copy** - `b = a` gives the same list two names. Use `a[:]` or `list(a)` for a copy.
- **Front operations are O(n)** - `insert(0, x)`, `pop(0)`, `del nums[0]` shift every element.
  - For a queue, use `collections.deque` (see 07).
- **in on a list is O(n)** - inside a loop that's O(n^2). Convert to a set first for O(1) checks.
- **Strings can't change** - `s[0] = "H"` raises `TypeError`.
  - Convert with `list(s)`, edit, then `"".join(...)`.
- **s += piece in a loop** - can cost O(n^2) in total. Append to a list and `join` once.
- **split() vs split(" ")** - no argument splits on runs of whitespace and drops empty pieces; `split(" ")` keeps empty strings.
- **Index errors** - `nums[len(nums)]` raises `IndexError`, but slices never do: `nums[10:20]` is just `[]`.
- **remove() and index()** - both act on the first match only, and raise `ValueError` if the value is missing.
- **Tuple of one** - `(5)` is the int 5; `(5,)` is a tuple.
- **Lists compare item by item** - `[1, 2] < [1, 3]` is `True`, so tuples and lists work as multi-field sort keys.
