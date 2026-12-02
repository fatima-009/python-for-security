# Common List Methods


## 1. Introduction

In the previous lesson you learned the list data type, how to access elements and how to slice lists. In this lesson you will learn some **common methods** used with lists, such as `append()`, `pop()` and `sort()`.

A **method** is a function that belongs to a value and is called with a dot: `my_list.method()`.

### Most list methods change the list in place

Lists are **mutable**, so most list methods **change the original list** directly instead of creating a new one. Because of this, these methods **return `None`**. Do not write `my_list = my_list.append(5)`, because that would replace your list with `None`.

```python
ports = [21, 22, 80]
result = ports.append(443)

print(ports)      # [21, 22, 80, 443]
print(result)     # None
```

The two exceptions you will meet in this lesson are `pop()`, which returns the removed element, and `index()`, which returns a position.

---

## 2. Adding elements with `append()`

The **`append()`** method adds **one item to the end** of the list.

```python
ports = [21, 22, 80]
ports.append(443)

print(ports)      # [21, 22, 80, 443]
```

### Appending a list

If you append a list, the **entire list becomes a single element**, nested inside the original list:

```python
ports = [21, 22, 80, 443]
web_ports = [8080, 8443, 3000]

ports.append(web_ports)
print(ports)      # [21, 22, 80, 443, [8080, 8443, 3000]]
```

Notice how the whole `web_ports` list is **nested** inside `ports`.

---

## 3. Adding multiple elements with `extend()`

To add **each individual element** of one list to the end of another, use **`extend()`**. It is similar to `append()`, but it adds multiple elements.

```python
ports = [21, 22, 80, 443]
web_ports = [8080, 8443, 3000]

ports.extend(web_ports)
print(ports)      # [21, 22, 80, 443, 8080, 8443, 3000]
```

The nested list is gone, and the result is a single flat list.

### `append()` vs `extend()`

| | `append(x)` | `extend(iterable)` |
|---|-------------|--------------------|
| Adds | **One** element (`x` itself) | **Each item** of the iterable |
| With a list | Nests the whole list | Adds the items one by one |
| Example | `[1, 2].append([3, 4])` gives `[1, 2, [3, 4]]` | `[1, 2].extend([3, 4])` gives `[1, 2, 3, 4]` |

`extend()` accepts any iterable, so with a string it adds the **individual characters**:

```python
letters = ['a']
letters.extend('bc')
print(letters)    # ['a', 'b', 'c']

letters = ['a']
letters.append('bc')
print(letters)    # ['a', 'bc']
```

---

## 4. Inserting elements with `insert()`

To put an element at a **specific position**, use **`insert()`**. It takes **two arguments**: the **index** where you want the new item, and the **item** itself.

```python
ports = [21, 22, 80, 443]
ports.insert(2, 25)

print(ports)      # [21, 22, 25, 80, 443]
```

The number `25` is inserted at index `2`, and the elements that were at index 2 and after are **shifted to the right**.

More examples:

```python
ports.insert(0, 20)       # at the very start
print(ports)              # [20, 21, 22, 25, 80, 443]

ports.insert(100, 9999)   # an index beyond the end puts it at the end
print(ports)              # [20, 21, 22, 25, 80, 443, 9999]
```

Unlike assigning to an index, `insert()` does **not** raise an `IndexError` when the index is too large.

---

## 5. Removing elements

There are three ways to remove elements from a list, and each works differently.

### `remove()`: remove by value

The **`remove()`** method takes the **value** of the element to remove.

```python
scores = [5, 10, 15, 20, 30, 30]
scores.remove(30)

print(scores)     # [5, 10, 15, 20, 30]
```

It removes only the **first occurrence** of the value, not all of them:

```python
scores = [5, 10, 15, 20, 30, 30, 30]
scores.remove(30)

print(scores)     # [5, 10, 15, 20, 30, 30]
```

If the value is not in the list, Python raises a `ValueError`:

```python
scores.remove(99)
# ValueError: list.remove(x): x not in list
```

### `pop()`: remove by index

The **`pop()`** method removes the element at a **specific index** and **returns** it.

```python
tools = ['nmap', 'nikto', 'hydra', 'john', 'sqlmap']

removed = tools.pop(1)
print(removed)    # nikto
print(tools)      # ['nmap', 'hydra', 'john', 'sqlmap']
```

If you **don't give an index**, `pop()` removes the **last** element:

```python
last = tools.pop()
print(last)       # sqlmap
print(tools)      # ['nmap', 'hydra', 'john']
```

Popping from an empty list, or with an index that does not exist, raises an `IndexError`:

```python
[].pop()
# IndexError: pop from empty list

tools.pop(10)
# IndexError: pop index out of range
```

### Comparing the ways to remove

| Method | Removes by | Returns the element? | Example |
|--------|------------|----------------------|---------|
| `remove(value)` | Value (first match) | No (`None`) | `scores.remove(30)` |
| `pop(index)` | Index (default: last) | Yes | `tools.pop(1)` |
| `del my_list[index]` | Index (from the previous lesson) | No (it is a statement) | `del tools[1]` |

---

## 6. Clearing a list with `clear()`

The **`clear()`** method **empties** the list, removing every element.

```python
items = [1, 2, 3, 4, 5]
items.clear()

print(items)      # []
```

The list itself still exists. It is just empty.

---

## 7. Sorting a list

### `sort()`: sort in place

The **`sort()`** method sorts the elements **in place**, which means the **original list is changed**. By default the order is **ascending** (smallest to largest, or A to Z).

```python
nums = [48, 7, 92, 3, 15, 61]
nums.sort()

print(nums)       # [3, 7, 15, 48, 61, 92]
```

Since it works in place, `sort()` returns `None`.

### `sorted()`: a new sorted list

In contrast, the **`sorted()`** function works with **any iterable** and **returns a new sorted list**, leaving the original untouched.

```python
nums = [48, 7, 92, 3, 15, 61]
sorted_nums = sorted(nums)

print(nums)           # [48, 7, 92, 3, 15, 61]
print(sorted_nums)    # [3, 7, 15, 48, 61, 92]
```

Because it accepts any iterable, `sorted()` also works with strings and tuples. The result is always a **list**:

```python
print(sorted('python'))      # ['h', 'n', 'o', 'p', 't', 'y']
print(sorted((3, 1, 2)))     # [1, 2, 3]
```

An **iterable** is an object you can loop over, getting its items one at a time. You will learn how loops work in a future lesson.

### `sort()` vs `sorted()`

| | `my_list.sort()` | `sorted(my_list)` |
|---|------------------|-------------------|
| Type | Method of lists | Built-in function |
| Changes the original? | **Yes** | **No** |
| Returns | `None` | A **new list** |
| Works with | Lists only | Any iterable |

### Optional parameters

Both `sort()` and `sorted()` accept the optional **`key`** and **`reverse`** parameters. The lecture says you will learn more about these in a future lesson. As a quick preview, `reverse=True` sorts from largest to smallest:

```python
print(sorted(nums, reverse=True))    # [92, 61, 48, 15, 7, 3]

nums.sort(reverse=True)
print(nums)                          # [92, 61, 48, 15, 7, 3]
```

### Sorting notes (extras)

- Strings are sorted by their character codes, so **uppercase letters come before lowercase letters**:

```python
words = ['banana', 'apple', 'Cherry']
print(sorted(words))                 # ['Cherry', 'apple', 'banana']
```

- A list with values that cannot be compared, such as a string and a number, cannot be sorted:

```python
sorted(['a', 1])
# TypeError: '<' not supported between instances of 'int' and 'str'
```

---

## 8. Reversing a list with `reverse()`

The **`reverse()`** method reverses the order of the elements **in place**.

```python
vals = [60, 50, 40, 30, 20, 10]
vals.reverse()

print(vals)       # [10, 20, 30, 40, 50, 60]
```

Note that `reverse()` just **flips the current order**. It does not sort. It also returns `None`.

An alternative that does **not** change the original is a reversed slice, which creates a new list:

```python
vals2 = [1, 2, 3]

print(vals2[::-1])    # [3, 2, 1]
print(vals2)          # [1, 2, 3]
```

---

## 9. Finding an element's position with `index()`

The **`index()`** method returns the **first index** where an element is found.

```python
tools = ['Nmap', 'Nikto', 'Hydra', 'Nmap']

print(tools.index('Hydra'))    # 2
print(tools.index('Nmap'))     # 0   (the first match only)
```

You can pass a **start position** as a second argument to search from a later point. This finds the second `'Nmap'`:

```python
print(tools.index('Nmap', 1))  # 3
```

If the element is not in the list, Python raises a **`ValueError`**:

```python
tools.index('Metasploit')
# ValueError: 'Metasploit' is not in list
```

To avoid the error, check with `in` first:

```python
if 'Metasploit' in tools:
    print(tools.index('Metasploit'))
```

---

## 10. A few more methods (extras)

The lecture says there are a few more list methods beyond these. Two useful ones:

| Method | What it does | Example |
|--------|--------------|---------|
| `count(value)` | Returns how many times a value appears | `tools.count('Nmap')` gives `2` |
| `copy()` | Returns a new copy of the list | `backup = tools.copy()` |

```python
print(tools.count('Nmap'))    # 2
print(tools.count('Zap'))     # 0

backup = tools.copy()
backup.append('x')

print(tools)     # ['Nmap', 'Nikto', 'Hydra', 'Nmap']
print(backup)    # ['Nmap', 'Nikto', 'Hydra', 'Nmap', 'x']
```

---

## 11. Using several methods together

Each method works on the list as it is at that moment, so you can use them one after another:

```python
data = [3, 1, 2]

data.append(4)       # [3, 1, 2, 4]
data.insert(0, 0)    # [0, 3, 1, 2, 4]
data.remove(1)       # [0, 3, 2, 4]
last = data.pop()    # data is [0, 3, 2], last is 4
data.sort()          # [0, 2, 3]
data.reverse()       # [3, 2, 0]

print(data, last)    # [3, 2, 0] 4
```

---

## 12. Summary table

| Method | What it does | Returns | Changes the list? |
|--------|--------------|---------|-------------------|
| `append(x)` | Adds one item to the end | `None` | Yes |
| `extend(iterable)` | Adds every item of an iterable to the end | `None` | Yes |
| `insert(i, x)` | Inserts an item at index `i` | `None` | Yes |
| `remove(x)` | Removes the first item equal to `x` | `None` | Yes |
| `pop(i)` | Removes and returns the item at index `i` (default: last) | The item | Yes |
| `clear()` | Removes all items | `None` | Yes |
| `sort()` | Sorts the list in place | `None` | Yes |
| `sorted(x)` | Returns a new sorted list | A new list | No |
| `reverse()` | Reverses the list in place | `None` | Yes |
| `index(x)` | Returns the first index of `x` | An integer | No |
| `count(x)` | Counts how many times `x` appears | An integer | No |
| `copy()` | Returns a copy of the list | A new list | No |

---

## 13. Errors to recognize

| Error | Cause | Example |
|-------|-------|---------|
| `ValueError` | `remove()` or `index()` with a value that is not in the list | `tools.index('Metasploit')` |
| `IndexError` | `pop()` on an empty list or with an index that is too large | `[].pop()` |
| `TypeError` | Sorting values that cannot be compared | `sorted(['a', 1])` |

---

## 14. Why this matters in cybersecurity

- **Collecting results** as a scan runs by adding each open port or finding to a list with `append()`.
- **Merging lists** of targets, usernames or wordlists with `extend()`.
- **Removing** an address from a target list or a host from a blocklist with `remove()`.
- **Sorting** ports, IP addresses or timestamps to make output readable.
- **Finding the position** of a keyword or a value in a list of log fields with `index()`.
- **Processing a queue** of tasks by taking the last item with `pop()`.