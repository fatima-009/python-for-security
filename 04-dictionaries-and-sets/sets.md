# Sets in Python


## 1. What is a set?

A **set** is a built-in data structure that **does not store duplicate values**. Adding a duplicate keeps only one copy.

Sets are:

- **Mutable**: you can add and remove elements.
- **Unordered**: elements have **no position**, so you cannot use an index or a key to get one.
- **Unique**: every element appears once.

Elements can be numbers, strings, or tuples of numbers and strings. Sets also support the mathematical operations **union, intersection, difference and symmetric difference**.

```python
print({1, 2, 2, 3, 3, 3})    # {1, 2, 3}
```

Because sets are unordered, the **order shown when printing is arbitrary**. Do not rely on it.

```python
open_ports = {21, 22, 23, 80, 443}
open_ports[0]
# TypeError: 'set' object is not subscriptable
```

### What can be an element?

Elements must be **hashable** (immutable). A list cannot be an element, and a tuple that **contains a list** cannot either:

```python
{[1, 2]}
# TypeError: unhashable type: 'list'

{([1], 2)}
# TypeError: unhashable type: 'list'
```

A tuple of numbers and strings is fine: `{(1, 'a'), (2, 'b')}`.

---

## 2. Creating a set

Write the elements inside **curly braces**, separated by commas.

```python
open_ports = {21, 22, 23, 80, 443}
print(type(open_ports))    # <class 'set'>
```

### The empty set

Empty curly braces `{}` create a **dictionary**, not a set. To make an empty set, use **`set()`**.

```python
print(type(set()))    # <class 'set'>
print(type({}))       # <class 'dict'>
```

`set()` can also convert another iterable, and duplicates are dropped:

```python
print(set([1, 1, 2]))    # {1, 2}
```

---

## 3. Adding elements

`add()` adds one element.

```python
open_ports.add(8080)
print(open_ports)    # {80, 8080, 21, 22, 23, 443}
```

Adding an element that **already exists** changes nothing:

```python
open_ports.add(80)
print(open_ports)    # {80, 8080, 21, 22, 23, 443}
```

---

## 4. Removing elements

| Method | What it does | If the element is missing |
|--------|--------------|---------------------------|
| `remove(x)` | Removes `x` | Raises a `KeyError` |
| `discard(x)` | Removes `x` | Does **nothing** |
| `clear()` | Removes **all** elements | |

```python
open_ports.remove(23)
print(open_ports)         # {80, 8080, 21, 22, 443}

open_ports.discard(23)    # no error, 23 is already gone

open_ports.remove(23)
# KeyError: 23
```

```python
open_ports.clear()
print(open_ports)         # set()
```

An empty set is printed as `set()`.

---

## 5. Comparing sets

```python
a = {21, 22, 80, 443, 8080}
b = {22, 80, 443, 3306}
```

| Method | Question it answers | Result for `a` and `b` |
|--------|---------------------|------------------------|
| `b.issubset(a)` | Are **all** elements of `b` in `a`? | `False` (`3306` is not in `a`) |
| `a.issuperset(b)` | Does `a` contain **all** elements of `b`? | `False` |
| `a.isdisjoint(b)` | Do they have **nothing in common**? | `False` (`22`, `80` and `443` are shared) |

```python
print(b.issubset(a))        # False
print(a.issuperset(b))      # False
print(a.isdisjoint(b))      # False
```

When they do match:

```python
print({22, 80}.issubset(a))       # True
print(a.issuperset({22, 80}))     # True
print({1, 2}.isdisjoint({3, 4}))  # True
```

---

## 6. Set operators

Each operator returns a **new set**.

| Operator | Name | Meaning | `a` and `b` give |
|----------|------|---------|------------------|
| `a \| b` | Union | Everything from **both** | `{3306, 80, 8080, 21, 22, 443}` |
| `a & b` | Intersection | Only what is **in both** | `{80, 443, 22}` |
| `a - b` | Difference | In `a` but **not** in `b` | `{8080, 21}` |
| `a ^ b` | Symmetric difference | In **either**, but **not both** | `{3306, 8080, 21}` |

```python
print(a | b)    # {3306, 80, 8080, 21, 22, 443}
print(a & b)    # {80, 443, 22}
print(a - b)    # {8080, 21}
print(b - a)    # {3306}
print(a ^ b)    # {3306, 8080, 21}
```

The order of the sets matters for **difference**: `a - b` and `b - a` are different.

### Methods with the same meaning (extras)

```python
a.union(b)                    # same as a | b
a.intersection(b)             # same as a & b
a.difference(b)               # same as a - b
a.symmetric_difference(b)     # same as a ^ b
```

### Compound assignment operators

Each operator has a version with `=` that **updates the first set**:

```
|=   &=   -=   ^=
```

```python
c = set(a)
c -= b
print(c)    # {8080, 21}
```

`c -= b` finds the difference and stores the result in `c`. The others work the same way (`|=` gives the union, `&=` the intersection, `^=` the symmetric difference).

`c = set(a)` makes a **copy** first, so `a` is not changed.

---

## 7. Checking membership

The `in` operator returns `True` or `False`.

```python
print(80 in a)        # True
print(25 in a)        # False
print(25 not in a)    # True
```

Checking membership in a set is **fast**, even for very large sets.

---

## 8. Removing duplicates from a list (extra)

Converting a list to a set drops the duplicates:

```python
ips = ['10.0.0.1', '10.0.0.2', '10.0.0.1', '10.0.0.3', '10.0.0.2']

unique_ips = set(ips)
print(len(unique_ips))        # 3
print(sorted(unique_ips))     # ['10.0.0.1', '10.0.0.2', '10.0.0.3']
```

`sorted()` gives a list in a fixed order, which is useful because a set has none.

---

## 9. Summary table

| Task | Syntax | Notes |
|------|--------|-------|
| Create | `{1, 2, 3}` | Duplicates are dropped |
| Empty set | `set()` | `{}` makes a dictionary |
| Convert | `set(my_list)` | Removes duplicates |
| Add | `s.add(x)` | No change if `x` already exists |
| Remove | `s.remove(x)` | `KeyError` if missing |
| Remove safely | `s.discard(x)` | No error if missing |
| Remove all | `s.clear()` | Gives `set()` |
| Subset / superset | `a.issubset(b)` / `a.issuperset(b)` | `True` or `False` |
| No overlap | `a.isdisjoint(b)` | `True` or `False` |
| Union | `a \| b` | All elements |
| Intersection | `a & b` | Shared elements |
| Difference | `a - b` | Only in `a` |
| Symmetric difference | `a ^ b` | In one set only |
| Update in place | `\|=  &=  -=  ^=` | Result stored in the first set |
| Membership | `x in s` | `True` or `False` |

---

## 10. Why this matters in cybersecurity

- **Removing duplicate** IP addresses, usernames or hashes from a log.
- **Comparing two scans** to find new open ports (`new - old`) or closed ones (`old - new`).
- **Finding what two lists share**, such as a blocklist and the IPs seen today, with `&`.
- **Fast checks** of whether an item is in a large allowlist or blocklist.