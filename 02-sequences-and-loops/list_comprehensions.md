# List Comprehensions and Useful List Functions 

## 1. The loop version

Building a list with a loop takes several lines:

```python
multiples = []

for num in range(31):
    if num % 3 == 0:
        multiples.append(num)

print(multiples)
# [0, 3, 6, 9, 12, 15, 18, 21, 24, 27, 30]
```

The code creates an empty list, loops through `0` to `30`, checks the condition, and appends the numbers that pass.

---

## 2. List comprehension

A **list comprehension** creates a new list **in one line**, by putting the loop and the condition inside square brackets.

```python
multiples = [num for num in range(31) if num % 3 == 0]
print(multiples)
# [0, 3, 6, 9, 12, 15, 18, 21, 24, 27, 30]
```

The pattern is:

```python
[expression for item in iterable if condition]
```

| Part | Meaning |
|------|---------|
| `expression` | What goes into the new list |
| `for item in iterable` | The loop |
| `if condition` | Optional filter. Only items that pass are included |

The `if` part is optional. Without it, every item is included:

```python
print([num * num for num in range(1, 6)])
# [1, 4, 9, 16, 25]
```

---

## 3. Conditional expressions in a comprehension

An `if`/`else` placed at the **start** (inside the expression) changes **what** is added for each item. Every item is still included.

```python
numbers = [1, 2, 3, 4, 5, 6]
result = [(num, 'Even') if num % 2 == 0 else (num, 'Odd') for num in numbers]

print(result)
# [(1, 'Odd'), (2, 'Even'), (3, 'Odd'), (4, 'Even'), (5, 'Odd'), (6, 'Even')]
```

Each number becomes a **tuple** of the number and the word `Even` or `Odd`.

### `if` at the end vs `if`/`else` at the start

| Position | Form | Effect |
|----------|------|--------|
| At the end | `[x for x in items if condition]` | **Filters**: some items are left out |
| At the start | `[a if condition else b for x in items]` | **Chooses a value**: all items are kept |

```python
ports = [21, 22, 80, 443, 3306, 8080]

print([p for p in ports if p > 1023])            # [3306, 8080]
print(['high' if p > 1023 else 'low' for p in ports])
# ['low', 'low', 'low', 'low', 'high', 'high']
```

---

## 4. `filter()`

`filter()` **selects the items** of an iterable that meet a condition. It takes a **function** and an **iterable**. Items for which the function returns `True` are kept.

```python
words = ['admin', 'ssh', 'password', 'root', 'firewall', 'ip']

def is_long_word(word):
    return len(word) > 5

long_words = list(filter(is_long_word, words))
print(long_words)
# ['password', 'firewall']
```

Pass the function **without parentheses**: `is_long_word`, not `is_long_word()`. `filter()` returns a `filter` object, so wrap it in `list()` to see the items.

---

## 5. `map()`

`map()` **applies a function to every item** of an iterable. It also takes a function and an iterable.

```python
celsius = [0, 25, 50, 75, 100]

def to_fahrenheit(temp):
    return (temp * 9/5) + 32

fahrenheit = list(map(to_fahrenheit, celsius))
print(fahrenheit)
# [32.0, 77.0, 122.0, 167.0, 212.0]
```

Built-in functions and methods work too:

```python
print(list(map(str.upper, ['a', 'b'])))    # ['A', 'B']
```

| | `filter(func, iterable)` | `map(func, iterable)` |
|---|--------------------------|-----------------------|
| Purpose | **Keeps** some items | **Changes** every item |
| Function returns | `True` or `False` | The new value |
| Length of result | Same or shorter | Same |

---

## 6. `sum()`

`sum()` **adds up** the values of an iterable such as a list or tuple.

```python
values = [4, 8, 12, 16]

print(sum(values))    # 40
```

### The `start` argument

An optional `start` value is **added to the total**. It can be given as a positional argument or as a keyword argument. The keyword form is a little more explicit.

```python
print(sum(values, 10))          # 50   (positional)
print(sum(values, start=10))    # 50   (keyword)
```

Extras: `sum([])` is `0`, and `sum` works with floats too (`sum([0.5, 0.25])` is `0.75`).

---

## 7. Summary table

| Tool | What it does | Example | Result |
|------|--------------|---------|--------|
| `[x for x in items]` | Builds a list | `[n * n for n in range(1, 6)]` | `[1, 4, 9, 16, 25]` |
| `[x for x in items if cond]` | Builds a filtered list | `[p for p in ports if p > 1023]` | `[3306, 8080]` |
| `[a if cond else b for x in items]` | Chooses a value per item | `['high' if p > 1023 else 'low' for p in ports]` | a list of labels |
| `filter(func, items)` | Keeps items where `func` is `True` | `list(filter(is_long_word, words))` | `['password', 'firewall']` |
| `map(func, items)` | Applies `func` to each item | `list(map(to_fahrenheit, celsius))` | a list of new values |
| `sum(items, start)` | Adds all items | `sum(values, 10)` | `50` |

---

## 8. Why this matters in cybersecurity

- **Filtering** a list of ports to find the ones that are open or high.
- **Cleaning data**, such as turning a list of usernames into lowercase with `map()`.
- **Labeling** log entries or results with a conditional expression.
- **Counting or totaling** values, such as failed logins per hour, with `sum()`.
- Writing **short, readable** one-line code in scripts.