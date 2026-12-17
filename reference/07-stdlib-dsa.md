# 07 - Standard Library for DSA (stub)

## Syntax cheat

```py
from collections import deque
q = deque([start]); q.append(x); q.popleft()     # queue, O(1) both ends
import heapq
heapq.heappush(h, x); heapq.heappop(h); h[0]     # MIN-heap: push/pop O(log n), peek O(1)
heapq.heapify(nums)                              # O(n), in place
heapq.nlargest(k, nums)                          # O(n log k)
from bisect import bisect_left, bisect_right
bisect_left(sorted_nums, x)                      # first index where x fits, O(log n)
from itertools import accumulate
list(accumulate(nums))                           # prefix sums, O(n)
import math
math.inf, math.gcd(a, b), math.isqrt(n), math.ceil(x)
```

---

## deque

```python
# Title: deque as a queue (BFS order)
# Source: new (stdlib stub)
from collections import deque
q = deque([1, 2])
q.append(3)               # O(1), right end
q.appendleft(0)           # O(1), left end
print(q.popleft())        # O(1); list.pop(0) would be O(n) -> 0
print(q.pop())            # O(1) -> 3
print(list(q), len(q))    # -> [1, 2] 2
print(q[0], q[-1])        # ends are O(1); the middle is O(n) -> 1 2
```

## heapq

```python
# Title: Min-heap; negate for a max-heap
# Source: built-ins-drill1 #7 (nlargest), new examples
import heapq
h = []
for x in [5, 1, 8, 3]:
    heapq.heappush(h, x)          # O(log n)
print(h[0])                       # smallest, O(1) -> 1
print(heapq.heappop(h))           # O(log n) -> 1
print(heapq.heappop(h))           # -> 3

max_h = []
for x in [5, 1, 8, 3]:
    heapq.heappush(max_h, -x)     # store negatives
print(-heapq.heappop(max_h))      # largest -> 8

nums = [4, 1, 3, 1, 5]
print(heapq.nlargest(3, nums))    # O(n log k) -> [5, 4, 3]
print(heapq.nsmallest(2, nums))   # -> [1, 1]

pairs = []
heapq.heappush(pairs, (2, "b"))   # tuples compare by first item, then second
heapq.heappush(pairs, (1, "z"))
print(heapq.heappop(pairs))       # -> (1, 'z')
```

## bisect

```python
# Title: Binary search on a sorted list
# Source: new (stdlib stub)
from bisect import bisect_left, bisect_right, insort
nums = [1, 3, 3, 5]
print(bisect_left(nums, 3))      # first index >= 3, O(log n) -> 1
print(bisect_right(nums, 3))     # first index > 3 -> 3
print(bisect_left(nums, 4))      # where 4 would go -> 3
insort(nums, 4)                  # O(log n) search + O(n) insert
print(nums)                      # -> [1, 3, 3, 4, 5]
```

## itertools

```python
# Title: accumulate (prefix sums) returns an iterator
# Source: built-ins-drill1 #6
from itertools import accumulate
nums = [4, 1, 3, 1, 5]
prefix = accumulate(nums)        # nothing computed yet
print(type(prefix).__name__)     # -> accumulate
print(list(prefix))              # O(n) -> [4, 5, 8, 9, 14]
print(list(prefix))              # an iterator is used up after one pass -> []
print(list(accumulate(nums, initial=0)))   # handy for range sums -> [0, 4, 5, 8, 9, 14]
```

## math

```python
# Title: math helpers
# Source: new (stdlib stub)
import math
print(math.inf > 10**18)         # -> True
print(math.gcd(12, 18))          # O(log min) -> 6
print(math.isqrt(50))            # integer square root -> 7
print(math.ceil(7 / 2))          # -> 4
print(math.floor(-3.5))          # -> -4
print((7 + 2 - 1) // 2)          # ceil without floats -> 4
```

---

## Behavior and gotchas

- **heapq is a min-heap only** - push `-x` to get a max-heap, and negate again when you pop.
- **heapq works on a plain list** - `h[0]` is the smallest item, but `h` as a whole is NOT sorted.
- **heap ties** - with `(priority, item)` tuples, a tie on priority compares `item`. If items can't be compared (like nodes), add a counter: `(priority, count, item)`.
- **accumulate returns an iterator** - it can only be looped once. Wrap it in `list(...)` to keep it.
- **deque middle access is O(n)** - fast only at the two ends.
- **bisect needs a sorted list** - on unsorted input it gives wrong answers with no error.

## To add later

- `itertools`: `combinations`, `permutations`, `product`, `pairwise`
- `functools.cache`
- `collections.OrderedDict` (LRU cache problems)
