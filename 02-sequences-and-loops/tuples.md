# Tuples in Python


## 1. What is a tuple?

A **tuple** is an **ordered sequence of values**. It can mix data types.

```python
dev = ('Sara', 29, 'Pentester')
```

The **commas** create the tuple, so the parentheses are optional in an assignment:

```python
dev = 'Sara', 29, 'Pentester'
print(dev)         # ('Sara', 29, 'Pentester')
```

### One element and empty tuples

A tuple with **one element needs a trailing comma**. Without it, the parentheses are just grouping.

```python
single = (7,)
not_a_tuple = (7)

print(single)          # (7,)
print(not_a_tuple)     # 7
```

An empty tuple is written as `()`.

### Tuples are immutable

Lists are **mutable**, but tuples are **immutable**: their elements **cannot be changed** after creation. Trying to update one raises a `TypeError`.

```python
tools = ('Nmap', 'Nikto', 'Hydra', 'John')
tools[0] = 'Zap'
# TypeError: 'tuple' object does not support item assignment
```

---

## 2. Accessing elements

Use **bracket notation** with an index. Negative indexes count from the end.

```python
dev = ('Sara', 29, 'Pentester')
numbers = (10, 20, 30, 40, 50)

print(dev[1])          # 29
print(numbers[-2])     # 40
```

An index equal to or greater than the length raises an `IndexError`:

```python
numbers[9]
# IndexError: tuple index out of range
```

---

## 3. The `tuple()` constructor

`tuple()` converts an **iterable** (a string, a list or another tuple) into a tuple.

```python
print(tuple('Hira'))        # ('H', 'i', 'r', 'a')
print(tuple([1, 2, 3]))     # (1, 2, 3)
print(tuple((1, 2)))        # (1, 2)
```

---

## 4. Checking membership with `in`

```python
tools = ('Nmap', 'Nikto', 'Hydra', 'John')

print('Hydra' in tools)    # True
print('Zap' in tools)      # False
```

---

## 5. Unpacking

Unpack a tuple into variables, just like with lists.

```python
dev = ('Sara', 29, 'Pentester')
name, age, job = dev

print(name)     # Sara
print(age)      # 29
print(job)      # Pentester
```

With `*`, the remaining elements are collected into a **list** (not a tuple):

```python
name, *rest = dev

print(name)     # Sara
print(rest)     # [29, 'Pentester']
```

---

## 6. Simultaneous assignment

A tuple on the right side can be unpacked into the variables on the left. Python **evaluates the whole right side first**, then assigns.

```python
a, b = 5, 8
print(a, b)     # 5 8
```

This lets you **swap two values without a temporary variable**:

```python
a, b = b, a
print(a, b)     # 8 5
```

---

## 7. Returning a tuple from a function

Comma-separated values after `return` create **one tuple**. `return low, high` is the same as `return (low, high)`.

```python
def get_range():
    low = 1
    high = 1024
    return low, high

result = get_range()
print(result)       # (1, 1024)
```

The returned tuple can be **unpacked directly**:

```python
lo, hi = get_range()
print(lo)           # 1
print(hi)           # 1024
```

---

## 8. Slicing

Slicing works like it does for lists and strings, and it returns a **new tuple**. The end index is **not included**.

```python
ports = ('ftp', 'ssh', 'telnet', 'smtp')

print(ports[1:3])      # ('ssh', 'telnet')
```

---

## 9. Comparing tuples

Python compares tuples **lexicographically**: it compares the elements **from left to right**, and the **first unequal pair decides** the result.

```python
print((2, 8) < (3, 1))    # True   (2 < 3, so 8 and 1 are never compared)
```

If the first elements are equal, Python moves on to the next pair:

```python
print((4, 6) < (4, 9))    # True   (4 == 4, then 6 < 9)
```

If **all corresponding elements are equal**, the **shorter** tuple is smaller. Tuples of the same length with equal elements are equal:

```python
print((1, 2) < (1, 2, 3))    # True
print((1, 2) == (1, 2))      # True
```

The values in the first unequal pair must be **comparable**, otherwise Python raises a `TypeError`:

```python
print((1, 4) < (1, 'six'))
# TypeError: '<' not supported between instances of 'int' and 'str'
```

Later elements do not need to be comparable if an earlier pair already decides the result:

```python
print((1, 4) < (2, 'six'))    # True
```

---

## 10. Removing elements

Because tuples are immutable, you **cannot remove** an element:

```python
dev = ('Sara', 29, 'Pentester')
del dev[1]
# TypeError: 'tuple' object doesn't support item deletion
```

---

## 11. Choosing between tuples and lists

| Use a **list** when | Use a **tuple** when |
|---------------------|----------------------|
| The collection is **dynamic**: you need to add, remove or update elements | The data is **fixed** and should not change |
| Example: a list of scan results that grows | Example: a `(host, port)` pair or a range `(1, 1024)` |

---

## 12. Summary table

| Task | Syntax | Result |
|------|--------|--------|
| Create | `('Sara', 29)` or `'Sara', 29` | `('Sara', 29)` |
| One element | `(7,)` | `(7,)` |
| Empty | `()` | `()` |
| Convert | `tuple('Hira')` | `('H', 'i', 'r', 'a')` |
| Access | `dev[1]` | `29` |
| Slice | `ports[1:3]` | a new tuple |
| Membership | `'Hydra' in tools` | `True` |
| Unpack | `a, b, c = dev` | three variables |
| Swap | `a, b = b, a` | values swapped |
| Change or delete an element | `dev[0] = 'x'` / `del dev[0]` | `TypeError` |

---

## 13. Why this matters in cybersecurity

- Storing **fixed pairs** such as `(ip, port)` or `(username, password)`.
- **Returning several values** from a function, such as a status and a message.
- **Protecting data** that must not be changed accidentally, such as a list of default ports.
- **Swapping** and **unpacking** values in short, readable lines.