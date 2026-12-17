# Built-in Functions Cheatsheet

Built-ins plus the few standard-library tools used constantly. Example format: `expression` gives `result`.

## Size and math

| Function                  | Cost     | Example            | Result   |
| ------------------------- | -------- | ------------------ | -------- |
| `len(x)`                  | O(1)     | `len([4, 1, 3])`   | `3`      |
| `sum(it)`                 | O(n)     | `sum([4, 1, 3])`   | `8`      |
| `min(it)` / `max(it)`     | O(n)     | `max([4, 1, 3])`   | `4`      |
| `min(a, b)` / `max(a, b)` | O(1)     | `min(7, 2)`        | `2`      |
| `abs(x)`                  | O(1)     | `abs(-5)`          | `5`      |
| `divmod(a, b)`            | O(1)     | `divmod(17, 5)`    | `(3, 2)` |
| `pow(a, b, m)`            | O(log b) | `pow(2, 10, 1000)` | `24`     |
| `round(x)`                | O(1)     | `round(2.5)`       | `2`      |

## Building sequences

| Function            | Cost         | Example                 | Result            |
| ------------------- | ------------ | ----------------------- | ----------------- |
| `range(a, b, step)` | O(1) to make | `list(range(1, 10, 3))` | `[1, 4, 7]`       |
| `list(it)`          | O(n)         | `list("abc")`           | `['a', 'b', 'c']` |
| `tuple(it)`         | O(n)         | `tuple([1, 2])`         | `(1, 2)`          |
| `set(it)`           | O(n)         | `len(set([1, 1, 2]))`   | `2`               |
| `dict(pairs)`       | O(n)         | `dict([("a", 1)])`      | `{'a': 1}`        |
| `str(x)`            | O(digits)    | `str(42) + "!"`         | `'42!'`           |
| `int(s)`            | O(digits)    | `int("-12")`            | `-12`             |
| `float('inf')`      | O(1)         | `float('inf') > 10**18` | `True`            |

## Looping helpers

| Function               | Cost            | Example                         | Result                 |
| ---------------------- | --------------- | ------------------------------- | ---------------------- |
| `enumerate(it, start)` | O(1) per step   | `list(enumerate("ab"))`         | `[(0, 'a'), (1, 'b')]` |
| `zip(a, b)`            | O(1) per step   | `list(zip([1, 2], "ab"))`       | `[(1, 'a'), (2, 'b')]` |
| `zip(*grid)`           | O(rows \* cols) | `list(zip(*[[1, 2], [3, 4]]))`  | `[(1, 3), (2, 4)]`     |
| `reversed(seq)`        | O(1) per step   | `list(reversed([1, 2, 3]))`     | `[3, 2, 1]`            |
| `map(f, it)`           | O(1) per step   | `list(map(int, "3 1".split()))` | `[3, 1]`               |
| `filter(f, it)`        | O(1) per step   | `list(filter(None, [0, 1, 2]))` | `[1, 2]`               |

## Sorting and choosing

| Function                   | Cost       | Example                                           | Result            |
| -------------------------- | ---------- | ------------------------------------------------- | ----------------- |
| `sorted(it)`               | O(n log n) | `sorted([3, 1, 2])`                               | `[1, 2, 3]`       |
| `sorted(it, reverse=True)` | O(n log n) | `sorted([3, 1, 2], reverse=True)`                 | `[3, 2, 1]`       |
| `sorted(it, key=f)`        | O(n log n) | `sorted(["pear", "fig"], key=len)`                | `['fig', 'pear']` |
| `max(it, key=f)`           | O(n)       | `max(["pear", "fig"], key=len)`                   | `'pear'`          |
| `max(d, key=d.get)`        | O(n)       | `max({"a": 1, "b": 5}, key={"a": 1, "b": 5}.get)` | `'b'`             |

## True/False checks

| Function           | Cost                       | Example                             | Result  |
| ------------------ | -------------------------- | ----------------------------------- | ------- |
| `any(gen)`         | O(n), stops at first True  | `any(c.isupper() for c in "heLlo")` | `True`  |
| `all(gen)`         | O(n), stops at first False | `all(x > 0 for x in [3, -1, 2])`    | `False` |
| `isinstance(x, t)` | O(1)                       | `isinstance(3, int)`                | `True`  |
| `x in container`   | list O(n), set/dict O(1)   | `3 in {1, 2, 3}`                    | `True`  |

## Characters

| Function                              | Cost     | Example                | Result       |
| ------------------------------------- | -------- | ---------------------- | ------------ |
| `ord(c)`                              | O(1)     | `ord('c') - ord('a')`  | `2`          |
| `chr(i)`                              | O(1)     | `chr(ord('a') + 5)`    | `'f'`        |
| `str.isdigit` / `isalpha` / `isalnum` | O(n)     | `"a1".isalnum()`       | `True`       |
| `str.lower` / `upper`                 | O(n)     | `"AbC".lower()`        | `'abc'`      |
| `str.split`                           | O(n)     | `"a  b".split()`       | `['a', 'b']` |
| `str.join`                            | O(total) | `"-".join(["a", "b"])` | `'a-b'`      |

## Debugging

| Function                   | Cost      | Example                       | Result    |
| -------------------------- | --------- | ----------------------------- | --------- |
| `print(*args, end=, sep=)` | O(output) | `print(1, 2, sep=",")` prints | `1,2`     |
| `repr(x)`                  | O(n)      | `repr(" a ")`                 | `"' a '"` |
| `type(x)`                  | O(1)      | `type({}).__name__`           | `'dict'`  |

## Standard library (import first)

| Function                 | Cost            | Example                         | Result       |
| ------------------------ | --------------- | ------------------------------- | ------------ |
| `Counter(it)`            | O(n)            | `Counter("aab")["a"]`           | `2`          |
| `Counter.most_common(k)` | O(n log k)      | `Counter("aab").most_common(1)` | `[('a', 2)]` |
| `defaultdict(list)`      | O(1) per access | `defaultdict(list)["x"]`        | `[]`         |
| `accumulate(it)`         | O(n)            | `list(accumulate([4, 1, 3]))`   | `[4, 5, 8]`  |
| `heapq.nlargest(k, it)`  | O(n log k)      | `heapq.nlargest(2, [4, 1, 5])`  | `[5, 4]`     |
| `bisect_left(a, x)`      | O(log n)        | `bisect_left([1, 3, 5], 3)`     | `1`          |
| `math.gcd(a, b)`         | O(log)          | `math.gcd(12, 18)`              | `6`          |
| `math.isqrt(n)`          | O(1)\*          | `math.isqrt(50)`                | `7`          |

\* for normal-size ints.

Imports: `from collections import Counter, defaultdict, deque`, `from itertools import accumulate`, `import heapq`, `from bisect import bisect_left`, `import math`.
