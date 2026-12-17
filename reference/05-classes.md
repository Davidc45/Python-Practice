# 05 - Classes (stub)

> Stub: covers what LeetCode needs (reading `ListNode` / `TreeNode`, and a small class with methods). Expand after Stage 5-7.

## Syntax cheat

```py
class Dog:
    def __init__(self, name, age):     # runs when you call Dog(...)
        self.name = name               # attribute stored on this object
        self.age = age
    def sit(self):                     # every method takes self first
        return f"{self.name} sits"
d = Dog('Coco', 6)                     # create an object
d.name; d.sit()                        # attribute access O(1); method call O(1) + body
class ElectricCar(Car):                # inheritance
    def __init__(self, make):
        super().__init__(make)         # run the parent's __init__
```

---

## Examples

```python
# Title: A class with attributes and methods
# Source: PCC ch9 (dog.py)
class Dog:
    """A simple model of a dog."""
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def sit(self):
        return f"{self.name} sits!"

my_dog = Dog('Coco', 6)
print(my_dog.name, my_dog.age)     # O(1) -> Coco 6
print(my_dog.sit())                # -> Coco sits!
```

```python
# Title: Default attribute, a method that changes state, inheritance
# Source: PCC ch9 (car.py; the original used "return print(...)", which returns None)
class Car:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
        self.odometer = 0                  # starts at 0, not passed in

    def get_description(self):
        return f"{self.year} {self.make} {self.model}".title()

    def update_odometer(self, mileage):
        if mileage < self.odometer:
            return False                   # refuse, and report it
        self.odometer = mileage
        return True

class ElectricCar(Car):
    def __init__(self, make, model, year, battery=40):
        super().__init__(make, model, year)
        self.battery = battery

car = Car('toyota', 'prius', 2016)
print(car.get_description())       # -> 2016 Toyota Prius
print(car.update_odometer(37))     # -> True
print(car.update_odometer(22))     # can't roll back -> False
print(car.odometer)                # -> 37

leaf = ElectricCar('nissan', 'leaf', 2024)
print(leaf.get_description(), leaf.battery)   # inherited method -> 2024 Nissan Leaf 40
```

```python
# Title: LeetCode's ListNode: build and walk a linked list
# Source: LeetCode boilerplate
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

head = ListNode(1, ListNode(2, ListNode(3)))   # 1, 2, 3
node = head
values = []
while node:                    # O(n); stops when node is None
    values.append(node.val)
    node = node.next
print(values)                  # -> [1, 2, 3]
```

```python
# Title: LeetCode's TreeNode
# Source: LeetCode boilerplate
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

root = TreeNode(1, TreeNode(2), TreeNode(3))
print(root.val, root.left.val, root.right.val)   # -> 1 2 3
print(root.left.left)                            # missing child is None -> None
```

---

## Behavior and gotchas

- **self** - the object the method was called on. Every method lists it first, but you never pass it yourself.
  - Forgetting `self.` inside a method (`odometer = 0` instead of `self.odometer = 0`) makes a local variable that disappears.
- **Printing an object** - `print(node)` shows something like `<__main__.ListNode object at 0x...>`. Print `node.val` instead.
- **return print(...)** - returns `None`. Return the value and print outside.
- **Each object has its own attributes** - but a list defined directly in the class body (not in `__init__`) is shared by every object.
- **Node checks** - use `while node:` or `if node is None:`. Reading `node.next` when `node` is `None` raises `AttributeError`.

## To add later (Stage 5-7)
- `__repr__` for readable printing
- `__lt__` so objects can go into `heapq`
- `@dataclass` (optional)
