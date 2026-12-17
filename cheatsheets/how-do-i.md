# How Do I...?

Task, then the tool, then a one-line example. Costs are in `complexity.md`.

## Counting and grouping

- **Count items** -> `Counter` - `Counter("banana")["a"]` is `3`
- **Count with a plain dict** -> `.get` - `d[x] = d.get(x, 0) + 1`
- **Group by key** -> `defaultdict(list)` - `groups[word[0]].append(word)`
- **Most common item** -> `most_common` - `Counter(nums).most_common(1)[0][0]`
- **Key with the biggest value** -> `max(d, key=d.get)` (returns the key)
- **Count letters without a dict** -> array of 26 - `counts[ord(ch) - ord('a')] += 1`
- **Group anagrams** -> tuple key - `groups[tuple(sorted(word))].append(word)`

## Membership and uniqueness

- **Keys vs values membership** -> `in` checks keys - `k in d`; for values use `v in d.values()` (O(n))
- **Fast "have I seen this?"** -> set - `if x in seen: ...` then `seen.add(x)`
- **Remove duplicates** -> `set(nums)` (order lost), or `list(dict.fromkeys(nums))` (order kept)
- **Has duplicates?** -> `len(set(nums)) < len(nums)`
- **Items in both lists** -> `set(a) & set(b)`
- **Items in a but not b** -> `set(a) - set(b)`
- **Find an index by value** -> `{value: index}` dict while looping (Two Sum)

## Lists

- **Empty 2D grid** -> `[[0] * cols for _ in range(rows)]`
- **Copy a list** -> `nums[:]` or `list(nums)`
- **Reverse** -> `nums[::-1]` (new list) or `nums.reverse()` (in place, returns None)
- **Sort by a field** -> `sorted(items, key=lambda p: p[1])`
- **Sort descending then ascending** -> `key=lambda p: (-p[1], p[0])`
- **Last item** -> `nums[-1]`
- **Index and value together** -> `for i, x in enumerate(nums)`
- **Two lists side by side** -> `for a, b in zip(xs, ys)`
- **Transpose a grid** -> `[list(col) for col in zip(*grid)]`
- **Prefix sums** -> `list(accumulate(nums))`, or `list(accumulate(nums, initial=0))` for range sums
- **Running min/max** -> start with `float('inf')` / `float('-inf')`
- **k largest** -> `heapq.nlargest(k, nums)`
- **Queue (BFS)** -> `deque` with `append` / `popleft`
- **Stack** -> list with `append` / `pop`
- **Min-heap** -> `heapq.heappush(h, x)`, `heapq.heappop(h)`; for a max-heap push `-x`
- **Binary search position** -> `bisect_left(sorted_nums, x)`

## Strings

- **Change one character** -> `chars = list(s)`, edit, `"".join(chars)`
- **Build a string in a loop** -> append to a list, then `"".join(parts)`
- **Words in a sentence** -> `s.split()`
- **Join words** -> `" ".join(words)`
- **Only letters and digits** -> `[c.lower() for c in s if c.isalnum()]`
- **Is a palindrome?** -> `clean == clean[::-1]`
- **Letter to index 0-25** -> `ord(c) - ord('a')`; back with `chr(i + ord('a'))`
- **Parse "3 1 2" into ints** -> `list(map(int, s.split()))`
- **Is it a number?** -> `s.isdigit()`

## Numbers

- **Last digit / drop last digit** -> `n % 10` / `n //= 10`
- **Integer division** -> `//` (floors toward negative infinity)
- **Ceiling division** -> `(a + b - 1) // b` for positive numbers
- **Square root as an int** -> `math.isqrt(n)`
- **Check up to sqrt(n)** -> `while i * i <= n`
- **Middle index** -> `mid = (lo + hi) // 2`

## Functions

- **Return two values** -> `return a, b`, then `x, y = f()`
- **Optional list argument** -> `def f(items=None)` plus `if items is None: items = []`
- **Update an outer counter from a helper** -> `nonlocal count` inside the helper
- **Collect results from a helper** -> outer `result = []`, helper calls `result.append(...)` (no nonlocal needed)

## Checks

- **Any item matches** -> `any(cond(x) for x in nums)` (generator, no brackets)
- **All items match** -> `all(cond(x) for x in nums)`
- **Is None?** -> `x is None`
- **Is empty?** -> `if not nums:`
