# 06 - Recursion (stub)

> Stub: no stage exercises yet. Fill in after the recursion stage.

## Syntax cheat

```py
def f(n):
    if n == 0:            # base case: stops the recursion
        return 0
    return n + f(n - 1)   # recursive case: smaller input each time
def dfs(node):
    if node is None:
        return 0
    return 1 + max(dfs(node.left), dfs(node.right))
```

Cost: time = number of calls x work per call. Space = deepest chain of calls (the call stack).

---

## Examples

```python
# Title: Sum 1..n recursively
# Source: new (recursion stub)
def total(n):
    if n == 0:                 # base case
        return 0
    return n + total(n - 1)    # O(n) time, O(n) stack space

print(total(5))     # -> 15
```

```python
# Title: Recursion on a list with an index (no slicing)
# Source: new (recursion stub); see the slicing gotcha in 03
def list_sum(nums, i=0):
    if i == len(nums):
        return 0
    return nums[i] + list_sum(nums, i + 1)    # O(n); nums[1:] would make it O(n^2)

print(list_sum([4, 1, 3]))    # -> 8
```

```python
# Title: Tree depth
# Source: new (recursion stub), uses TreeNode from 05
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def max_depth(node):
    if node is None:
        return 0
    return 1 + max(max_depth(node.left), max_depth(node.right))   # O(n) time, O(height) space

root = TreeNode(1, TreeNode(2, TreeNode(4)), TreeNode(3))
print(max_depth(root))     # -> 3
```

---

## Behavior and gotchas

- **Base case first** - without one (or if it can't be reached), you get `RecursionError`.
- **Recursion limit** - Python stops at about 1000 nested calls by default.
  - A recursive solution on a 10^5-long list or linked list will crash. Use a loop, or `sys.setrecursionlimit(...)` as a last resort.
- **Return the recursive result** - writing `f(n - 1)` without `return` throws the answer away and gives back `None`.
- **Slicing in recursion** - `f(nums[1:])` copies on every call, which makes it O(n^2). Pass an index instead.
- **Shared state** - use a list you `.append()` to, or `nonlocal` for a counter (see 02).

## To add later
- Backtracking template (choose, recurse, undo)
- Memoization with `@cache` from `functools`
