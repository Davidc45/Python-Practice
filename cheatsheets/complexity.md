# Time Complexity Cheatsheet

n = size of the structure, k = size of the slice/argument, m = length of the other string or collection. Dict and set costs are averages.

## list

| Operation                                | Cost       | Note                                      |
| ---------------------------------------- | ---------- | ----------------------------------------- |
| `a[i]`, `a[i] = x`                       | O(1)       | `a[-1]` too                               |
| `len(a)`                                 | O(1)       | stored, not counted                       |
| `a.append(x)`                            | O(1)       | amortized                                 |
| `a.pop()`                                | O(1)       | from the end                              |
| `a.pop(0)`, `a.insert(0, x)`             | O(n)       | shifts everything; use `deque`            |
| `a.pop(i)`, `a.insert(i, x)`, `del a[i]` | O(n - i)   | shifts the tail                           |
| `a.remove(x)`                            | O(n)       | first match only; `ValueError` if missing |
| `x in a`, `a.index(x)`, `a.count(x)`     | O(n)       | linear scan                               |
| `a[i:j]`                                 | O(k)       | makes a copy                              |
| `a[:]`, `list(a)`, `a.copy()`            | O(n)       | shallow copy                              |
| `a[::-1]`                                | O(n)       | new reversed list                         |
| `a.reverse()`                            | O(n)       | in place, returns `None`                  |
| `a.sort()`, `sorted(a)`                  | O(n log n) | `.sort()` returns `None`                  |
| `min(a)`, `max(a)`, `sum(a)`             | O(n)       |                                           |
| `a + b`                                  | O(n + k)   | new list                                  |
| `a.extend(b)`                            | O(k)       |                                           |
| `[0] * n`                                | O(n)       |                                           |
| `[[0] * c for _ in range(r)]`            | O(r \* c)  | the safe way to build a grid              |
| `for x in a`                             | O(n)       |                                           |
| `a == b`                                 | O(n)       | item by item                              |

## dict

| Operation                           | Cost       | Note                     |
| ----------------------------------- | ---------- | ------------------------ |
| `d[k]`                              | O(1)       | `KeyError` if missing    |
| `d[k] = v`                          | O(1)       | add or overwrite         |
| `d.get(k, default)`                 | O(1)       | never raises, never adds |
| `k in d`                            | O(1)       | checks keys only         |
| `v in d.values()`                   | O(n)       | scan                     |
| `del d[k]`, `d.pop(k)`              | O(1)       |                          |
| `len(d)`                            | O(1)       |                          |
| `for k, v in d.items()`             | O(n)       | insertion order          |
| `max(d, key=d.get)`                 | O(n)       | returns the key          |
| `sorted(d)`                         | O(n log n) | sorted list of keys      |
| `d.copy()`, `dict(d)`               | O(n)       | shallow                  |
| `defaultdict` read of a missing key | O(1)       | creates the key          |
| `Counter(iterable)`                 | O(n)       |                          |
| `c.most_common(k)`                  | O(n log k) | O(n log n) with no k     |

## set

| Operation      | Cost                 | Note                         |
| -------------- | -------------------- | ---------------------------- |
| `s.add(x)`     | O(1)                 | duplicates ignored           |
| `x in s`       | O(1)                 | the main reason to use a set |
| `s.remove(x)`  | O(1)                 | `KeyError` if missing        |
| `s.discard(x)` | O(1)                 | no error if missing          |
| `set(a)`       | O(n)                 |                              |
| `a & b`        | O(min(len a, len b)) | intersection                 |
| `a \| b`       | O(len a + len b)     | union                        |
| `a - b`        | O(len a)             | difference                   |
| `len(s)`       | O(1)                 |                              |
| `for x in s`   | O(n)                 | no guaranteed order          |

## string

Strings can't change, so every "modifying" method builds a new string.

| Operation                                   | Cost               | Note                       |
| ------------------------------------------- | ------------------ | -------------------------- |
| `s[i]`                                      | O(1)               |                            |
| `len(s)`                                    | O(1)               |                            |
| `s[i:j]`                                    | O(k)               | copy                       |
| `s[::-1]`                                   | O(n)               |                            |
| `sub in s`, `s.find(sub)`                   | O(n \* m) worst    | usually close to O(n)      |
| `s == t`                                    | O(n)               |                            |
| `s + t`                                     | O(n + m)           | new string                 |
| `s += t` in a loop                          | O(n^2) total worst | use a list + `join`        |
| `"".join(parts)`                            | O(total length)    |                            |
| `s.split()`                                 | O(n)               |                            |
| `list(s)`                                   | O(n)               |                            |
| `s.lower()`, `s.strip()`, `s.replace(a, b)` | O(n)               | new string                 |
| `s.isdigit()`, `s.isalnum()`, `s.isalpha()` | O(n)               |                            |
| `ord(c)`, `chr(i)`                          | O(1)               |                            |
| `sorted(s)`                                 | O(n log n)         | gives a list of characters |

## deque (`collections.deque`)

| Operation                        | Cost            | Note                               |
| -------------------------------- | --------------- | ---------------------------------- |
| `q.append(x)`, `q.appendleft(x)` | O(1)            |                                    |
| `q.pop()`, `q.popleft()`         | O(1)            | use for BFS                        |
| `q[0]`, `q[-1]`                  | O(1)            | peek at the ends                   |
| `q[i]` (middle)                  | O(n)            | not for random access              |
| `len(q)`                         | O(1)            |                                    |
| `x in q`                         | O(n)            |                                    |
| `deque(maxlen=k)`                | O(1) per append | drops from the other end when full |

## heap (`heapq` on a list)

| Operation                           | Cost       | Note                             |
| ----------------------------------- | ---------- | -------------------------------- |
| `heapq.heappush(h, x)`              | O(log n)   |                                  |
| `heapq.heappop(h)`                  | O(log n)   | removes the smallest             |
| `h[0]`                              | O(1)       | peek at the smallest             |
| `heapq.heapify(a)`                  | O(n)       | in place                         |
| `heapq.heappushpop(h, x)`           | O(log n)   | push, then pop                   |
| `heapq.nlargest(k, a)`, `nsmallest` | O(n log k) |                                  |
| max-heap                            | same       | push `-x`, negate on pop         |
| `x in h`                            | O(n)       | a heap is not a search structure |
