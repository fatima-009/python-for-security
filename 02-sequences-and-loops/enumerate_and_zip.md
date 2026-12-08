# `enumerate()` and `zip()`

## 1. Tracking the index in a `for` loop

A plain `for` loop gives only the **items**, not their positions. One way to track the index is a manual counter:

```python
tools = ['Nmap', 'Nikto', 'Hydra', 'John']

index = 0

for tool in tools:
    print(f'Index {index} and tool {tool}')
    index += 1
```

```
Index 0 and tool Nmap
Index 1 and tool Nikto
Index 2 and tool Hydra
Index 3 and tool John
```

This works, but `enumerate()` is easier.

---

## 2. The `enumerate()` function

`enumerate()` keeps track of the index and returns an **enumerate object**. Converting it with `list()` shows what is inside:

```python
print(list(enumerate(tools)))
# [(0, 'Nmap'), (1, 'Nikto'), (2, 'Hydra'), (3, 'John')]
```

Each entry is a **tuple**: `(count, value)`.

### Using it in a loop

The loop **unpacks** each tuple into two variables, so no manual counter is needed:

```python
for index, tool in enumerate(tools):
    print(f'Index {index} and tool {tool}')
```

```
Index 0 and tool Nmap
Index 1 and tool Nikto
Index 2 and tool Hydra
Index 3 and tool John
```

### The `start` argument

By default the count starts at `0`. An optional second argument changes the starting number:

```python
for index, tool in enumerate(tools, 1):
    print(f'Index {index} and tool {tool}')
```

```
Index 1 and tool Nmap
Index 2 and tool Nikto
Index 3 and tool Hydra
Index 4 and tool John
```

`start=10` also works: the count becomes `10, 11, 12, 13`.

Only the **count** changes. The items are still the same, and the real list indexes still begin at `0`.

---

## 3. The `zip()` function

To loop over **several iterables at the same time**, use `zip()`. It combines them into pairs and returns an **iterator of tuples**.

```python
users = ['sara', 'omar', 'hina', 'bilal']
ids = [101, 102, 103, 104]

print(list(zip(users, ids)))
# [('sara', 101), ('omar', 102), ('hina', 103), ('bilal', 104)]
```

### Using it in a loop

```python
for name, uid in zip(users, ids):
    print(f'Name: {name}')
    print(f'ID: {uid}')
```

```
Name: sara
ID: 101
Name: omar
ID: 102
Name: hina
ID: 103
Name: bilal
ID: 104
```

Each tuple is unpacked into `name` and `uid`.

### More details (extras)

- **Different lengths:** `zip()` stops at the **shortest** iterable.

```python
print(list(zip(users, ids[:2])))
# [('sara', 101), ('omar', 102)]
```

- **Three or more iterables** work too:

```python
roles = ['admin', 'dev', 'guest', 'ops']

for name, uid, role in zip(users, ids, roles):
    print(name, uid, role)
```

```
sara 101 admin
omar 102 dev
hina 103 guest
bilal 104 ops
```

- **Making a dictionary** from two lists (dictionaries come in a later lesson):

```python
print(dict(zip(users, ids)))
# {'sara': 101, 'omar': 102, 'hina': 103, 'bilal': 104}
```

- A `zip` object can be used **only once**. After it is used up, it is empty:

```python
z = zip(users, ids)
print(list(z))    # [('sara', 101), ('omar', 102), ('hina', 103), ('bilal', 104)]
print(list(z))    # []
```

---

## 4. Using both together

Wrap `zip()` inside `enumerate()` to get a count **and** pairs. The pair needs its own parentheses when unpacking:

```python
for number, (name, uid) in enumerate(zip(users, ids), 1):
    print(number, name, uid)
```

```
1 sara 101
2 omar 102
3 hina 103
4 bilal 104
```

---

## 5. Summary table

| Function | What it does | Each item is | Example |
|----------|--------------|--------------|---------|
| `enumerate(iterable)` | Adds a count to each item | `(count, value)` | `enumerate(tools)` |
| `enumerate(iterable, start)` | Same, with a chosen starting count | `(count, value)` | `enumerate(tools, 1)` |
| `zip(a, b)` | Pairs items from several iterables | `(a_item, b_item)` | `zip(users, ids)` |

---

## 6. Why this matters in cybersecurity

- **Numbering results** in a report, such as scan findings, with `enumerate()`.
- **Showing the line number** while reading a log file.
- **Pairing usernames with passwords**, or hosts with ports, using `zip()`.
- **Walking through two related lists** at once, such as IPs and their statuses.