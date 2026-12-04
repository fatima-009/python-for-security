# Ranges in Python


## 1. What is `range()`?

The `range()` function **generates a sequence of integers**. It is mostly used with `for` loops.

```python
range(start, stop, step)
```

| Argument | Required? | Default | Meaning |
|----------|-----------|---------|---------|
| `stop` | Yes | none | Where the sequence ends (**not included**) |
| `start` | No | `0` | Where the sequence begins |
| `step` | No | `1` | How much to add each time |

---

## 2. Only `stop`

With one argument, the sequence starts at `0` and goes up to, but **not including**, `stop`.

```python
for num in range(4):
    print(num)
```

```
0
1
2
3
```

---

## 3. `start` and `stop`

Two arguments set where the sequence begins and ends.

```python
for port in range(20, 24):
    print(port)
```

```
20
21
22
23
```

The sequence starts at `20` and stops before `24`.

---

## 4. `start`, `stop` and `step`

The third argument changes the increment.

```python
print(list(range(5, 26, 5)))    # [5, 10, 15, 20, 25]
```

---

## 5. Counting down with a negative step

Use a **negative `step`** to count backwards. `start` must then be **bigger** than `stop`.

```python
for n in range(100, 0, -25):
    print(n)
```

```
100
75
50
25
```

If the direction does not match the step, the range is **empty** (no error):

```python
print(list(range(5, 1)))      # []
print(list(range(5, 5)))      # []
```

---

## 6. Converting a range to a list

A `range` object does not show its numbers when printed. Pass it to `list()` to get a list of integers.

```python
print(range(4))               # range(0, 4)
print(list(range(4)))         # [0, 1, 2, 3]

numbers = list(range(5, 26, 5))
print(numbers)                # [5, 10, 15, 20, 25]
```

---

## 7. Ranges are immutable

A `range` **cannot be changed** after it is created. A list can. Convert to a list first if you need to change values.

```python
r = range(4)
r[0] = 9
# TypeError: 'range' object does not support item assignment
```

Reading works fine:

```python
print(r[0], r[-1], len(r))    # 0 3 4
print(3 in r, 9 in r)         # True False
```

---

## 8. Errors

**No arguments:**

```python
range()
# TypeError: range expected at least 1 argument, got 0
```

**Floats are not allowed.** Only integers work.

```python
range(2.5)
# TypeError: 'float' object cannot be interpreted as an integer
```

**A step of zero:**

```python
range(1, 5, 0)
# ValueError: range() arg 3 must not be zero
```

---

## 9. Summary table

| Call | Result as a list |
|------|------------------|
| `range(4)` | `[0, 1, 2, 3]` |
| `range(3, 8)` | `[3, 4, 5, 6, 7]` |
| `range(5, 26, 5)` | `[5, 10, 15, 20, 25]` |
| `range(50, 0, -15)` | `[50, 35, 20, 5]` |
| `range(5, 1)` | `[]` |

---

## 10. Why this matters in cybersecurity

- **Port scanning** a range of ports, such as `range(1, 1025)`.
- **Looping a fixed number of times**, such as retrying a connection three times.
- **Scanning IP ranges** by looping over the last number of an address.
- **Counting down** or stepping through values in tests.