# Common Tuple Methods


## 1. Introduction

Tuples are **immutable**, so they cannot be changed after creation. That is why they have only **two methods**, `count()` and `index()`, and both only **read** the tuple. Besides these, the built-in `sorted()` function is often used with tuples.

```python
print([m for m in dir(()) if not m.startswith('_')])
# ['count', 'index']
```

---

## 2. The `count()` method

`count()` returns **how many times an item appears** in a tuple.

```python
tools = ('Nmap', 'Nikto', 'Hydra', 'Nmap', 'Burp')

print(tools.count('Nmap'))    # 2
```

If the item is **not in the tuple**, the result is `0`:

```python
print(tools.count('Zap'))     # 0
```

If you pass **no argument**, Python raises a `TypeError`:

```python
tools.count()
# TypeError: tuple.count() takes exactly one argument (0 given)
```

---

## 3. The `index()` method

`index()` returns the **index where an item is found** (the first match).

```python
tools = ('Nmap', 'Nikto', 'Hydra', 'John', 'Nmap', 'Hydra')

print(tools.index('Nikto'))    # 1
print(tools.index('Nmap'))     # 0   (the first match)
```

If the item cannot be found, Python raises a `ValueError`:

```python
tools.index('Zap')
# ValueError: tuple.index(x): x not in tuple
```

### Optional start index

A second argument sets **where the search starts**. Here it starts at index `3`, so it skips the first `'Hydra'` at index `2`:

```python
print(tools.index('Hydra'))       # 2
print(tools.index('Hydra', 3))    # 5
```

### Optional stop index

A third argument sets **where the search stops**. The search runs **up to, but not including**, that index.

```python
tools = ('Nmap', 'Nikto', 'Hydra', 'John', 'Nmap', 'Hydra', 'Zap', 'Hydra')

print(tools.index('Hydra', 2, 5))    # 2
```

The search starts at index `2` and stops before index `5`. Searching only indexes `3` and `4` finds no `'Hydra'`, so it raises a `ValueError`:

```python
tools.index('Hydra', 3, 5)
# ValueError: tuple.index(x): x not in tuple
```

---

## 4. The `sorted()` function

`sorted()` works on **any iterable**, including tuples. It always creates a **new list** of the sorted values. The original tuple is not changed (and it could not be, since tuples are immutable).

```python
nums = (42, 5, 77, 13, 9, 61, 28, 3)
result = sorted(nums)

print(result)          # [3, 5, 9, 13, 28, 42, 61, 77]
print(type(result))    # <class 'list'>
print(nums)            # (42, 5, 77, 13, 9, 61, 28, 3)
```

This is different from the list method `sort()`, which sorts **in place** and returns nothing. To get a tuple back, wrap the result in `tuple()`:

```python
print(tuple(result))   # (3, 5, 9, 13, 28, 42, 61, 77)
```

### The `key` argument

`key` customizes the sorting. It takes a function that is applied to each item, and the items are sorted by the result. Here they are sorted **by length**:

```python
words = ('Rust', 'Go', 'Python', 'C', 'Ruby', 'Python')

print(sorted(words, key=len))
# ['C', 'Go', 'Rust', 'Ruby', 'Python', 'Python']
```

Items with the same length keep their **original relative order** (`'Rust'` stays before `'Ruby'`).

### The `reverse` argument

`reverse=True` sorts in **descending** order:

```python
print(sorted(words, reverse=True))
# ['Rust', 'Ruby', 'Python', 'Python', 'Go', 'C']
```

### Using both together

```python
print(sorted(words, key=len, reverse=True))
# ['Python', 'Python', 'Rust', 'Ruby', 'Go', 'C']
```

The same `key` and `reverse` arguments also work with `sorted()` on lists, and with the list `sort()` method.

---

## 5. Summary table

| Method / function | What it does | Returns | Error case |
|-------------------|--------------|---------|------------|
| `count(x)` | Counts how many times `x` appears | An integer (`0` if missing) | `TypeError` with no argument |
| `index(x)` | Finds the first index of `x` | An integer | `ValueError` if `x` is not found |
| `index(x, start)` | Searches from `start` | An integer | `ValueError` if not found |
| `index(x, start, stop)` | Searches from `start` up to, not including, `stop` | An integer | `ValueError` if not found |
| `sorted(t)` | Sorts the items | A **new list** | `TypeError` if items cannot be compared |
| `sorted(t, key=..., reverse=...)` | Custom sorting | A **new list** | |

---

## 6. Why this matters in cybersecurity

- **Counting** how often a value (an IP address, a user or a port) appears in a fixed record.
- **Finding the position** of a value in fixed data.
- **Sorting** fixed results, such as ports or scores, without changing the original data.
- **Sorting by a rule** with `key`, for example by length or by a field.