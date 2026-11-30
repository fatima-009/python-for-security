# Lists in Python


## 1. Sequence types

Over the next few lessons you will learn about **lists, tuples and ranges**, which are three basic **sequence types** in Python. A sequence is a collection of items kept in a particular order. Strings are sequences too, which is why a lot of what you learned about strings (indexing, slicing, `len()`, `in`) works for lists as well.

---

## 2. What is a list?

A **list** is an **ordered sequence of elements**. The elements can be strings, numbers, or even other lists.

Lists are:

- **Ordered**: the elements keep the order in which you put them.
- **Mutable**: you can change them after they are created.
- **Zero-indexed**: the first element is at index `0`.

### Basic syntax

A list is written with **square brackets**, and the elements are separated by **commas**.

```python
tools = ['Nmap', 'Wireshark', 'Burp Suite']
```

```python
print(type(tools))    # <class 'list'>
```

An **empty list** is written as `[]`:

```python
empty = []
print(empty)          # []
```

### Mixed types

A list can hold different kinds of values, including another list:

```python
mixed = ['Sara', 21, 3.5, True, [1, 2]]
print(len(mixed))     # 5
```

---

## 3. Accessing list elements

To access an element, write the list name followed by the element's **index in square brackets**.

```python
tools = ['Nmap', 'Wireshark', 'Burp Suite']

print(tools[0])       # Nmap
print(tools[1])       # Wireshark
```

### Negative indexing

**Negative indexes** count from the **end** of the list. `-1` is the last element, `-2` is the second-to-last, and so on.

```python
print(tools[-1])      # Burp Suite
print(tools[-3])      # Nmap
```

| Element | `'Nmap'` | `'Wireshark'` | `'Burp Suite'` |
|---------|----------|---------------|----------------|
| Index | 0 | 1 | 2 |
| Negative index | -3 | -2 | -1 |

Using `-1` is the easiest way to get the last element of **any** list, whatever its length.

---

## 4. The `list()` constructor

Another way to create a list is to use the **`list()` constructor**. It **converts an iterable into a list**.

```python
analyst = 'Hamza'
print(list(analyst))     # ['H', 'a', 'm', 'z', 'a']
```

A string is an iterable, so `list()` splits it into a list of single characters.

```python
print(list('abc'))       # ['a', 'b', 'c']
print(list((1, 2)))      # [1, 2]
```

### What is an iterable?

An **iterable** is a special type of object that can be **looped over one item at a time**. Strings, lists and tuples are iterables. You will learn more about loops later.

---

## 5. Getting the length of a list

The **`len()`** function returns the **total number of elements** in a list.

```python
ports = [21, 22, 80, 443, 8080]

print(len(ports))     # 5
print(len([]))        # 0
```

For a nested list, the inner list counts as **one** element.

---

## 6. Updating list elements

Because lists are **mutable**, you can change an element by assigning a new value to its index.

```python
languages = ['Go', 'Ruby', 'Perl', 'Swift']
languages[0] = 'Kotlin'

print(languages)      # ['Kotlin', 'Ruby', 'Perl', 'Swift']
```

Negative indexes work too:

```python
languages[-1] = 'Rust'

print(languages)      # ['Kotlin', 'Ruby', 'Perl', 'Rust']
```

Notice that the **same list** was changed. No new list was created.

### Lists vs strings

This is a key difference. Strings are **immutable**, but lists are **mutable**.

```python
text = 'abc'
text[0] = 'z'
# TypeError: 'str' object does not support item assignment
```

### `IndexError`

You can update any element as long as you give a **valid index**. If the index (positive or negative) is **out of bounds**, Python raises an **`IndexError`**.

```python
languages = ['Go', 'Ruby', 'Perl', 'Swift']
languages[10] = 'Kotlin'
# IndexError: list assignment index out of range
```

```python
languages[-5] = 'Kotlin'
# IndexError: list assignment index out of range
```

Reading an index that does not exist also fails:

```python
print(languages[10])
# IndexError: list index out of range
```

A list of 4 elements has valid indexes `0` to `3`, and `-1` to `-4`.

---

## 7. Removing elements with `del`

To remove an element, use the **`del`** keyword followed by the element's index.

```python
student = ['Sana', 19, 'Cyber Student']
del student[1]

print(student)        # ['Sana', 'Cyber Student']
```

The element at index `1` (the number `19`) is removed, and the elements after it **shift** one position to the left. A negative index works as well:

```python
numbers = [1, 2, 3, 4]
del numbers[-1]

print(numbers)        # [1, 2, 3]
```

Using `del` with an index that does not exist also raises an `IndexError`.

---

## 8. Checking if an element is in a list

The **`in`** keyword checks whether an element is inside the list. It returns a **boolean**.

```python
tools = ['Nmap', 'Wireshark', 'Burp Suite']

print('Nmap' in tools)           # True
print('Metasploit' in tools)     # False
```

You can also use **`not in`** to check that something is missing:

```python
print('Metasploit' not in tools)    # True
```

### Important details

- `in` is **case-sensitive**: `'nmap' in tools` is `False`.
- For a list, `in` checks for a **whole element**, not part of an element. This is different from strings:

```python
print('Nm' in tools)      # False  (no element is exactly 'Nm')
print('nmap' in tools)    # False  (different capitalization)
```

---

## 9. Nested lists

A list can contain **other lists**. These are called **nested lists**.

```python
member = ['Omar', 28, ['Python', 'Go', 'Bash']]
```

This list has three elements: a string, a number and a **nested list** of three languages.

### Accessing the nested list

The nested list is at index `2`, because indexing starts at zero:

```python
print(member[2])         # ['Python', 'Go', 'Bash']
```

### Accessing an element inside the nested list

To get an element from the nested list, use **two indexes** one after the other. The first index picks the nested list, and the second picks the element inside it:

```python
print(member[2][1])      # Go
print(member[-1][-1])    # Bash
```

You can also **change** an element inside the nested list:

```python
member[2][0] = 'C'
print(member)            # ['Omar', 28, ['C', 'Go', 'Bash']]
```

---

## 10. Unpacking values from a list

**Unpacking** is a technique to **assign the values of a list to new variables** in one step.

```python
person = ['Omar', 41, 'Pentester']
name, age, job = person

print(name)     # Omar
print(age)      # 41
print(job)      # Pentester
```

The values are assigned **in order**: the first variable gets the first element, and so on.

### Collecting the rest with `*`

To collect the **remaining** elements, put an asterisk (`*`) before a variable name. The starred variable always becomes a **list**.

```python
name, *rest = person

print(name)     # Omar
print(rest)     # [41, 'Pentester']
```

The starred variable can also be in the middle or at the start:

```python
first, *middle, last = [1, 2, 3, 4, 5]
print(first, middle, last)     # 1 [2, 3, 4] 5

*init, final = [1, 2, 3]
print(init, final)             # [1, 2] 3
```

### `ValueError`

Without a starred variable, the **number of variables must match** the number of elements. Otherwise Python raises a **`ValueError`**.

```python
name, age, job, city = person
# ValueError: not enough values to unpack (expected 4, got 3)
```

```python
a, b = person
# ValueError: too many values to unpack (expected 2)
```

---

## 11. Slicing lists

The **slice operator** (`:`) lets you access a **portion of a list**, just like with strings.

```python
drinks = ['Tea', 'Coffee', 'Juice', 'Lassi', 'Milk']

print(drinks[1:4])       # ['Coffee', 'Juice', 'Lassi']
```

- The **start index** is `1` (the second element).
- The **end index** is `4`, and the slice goes **up to, but not including**, the element at that index.
- The result is a **new list**.

### The step interval

You can add a third value, the **step**, which decides how much to increment between indexes: `[start:stop:step]`.

```python
numbers = [10, 20, 30, 40, 50, 60]

print(numbers[1::2])     # [20, 40, 60]
```

How to read `numbers[1::2]`:

- The start index is `1` (the first value we want is at index 1).
- The end index is omitted, so the slice goes **through the end** of the list.
- The step is `2`, so it moves two positions at a time instead of the default `1`.

### More slicing examples (extras)

```python
print(numbers[::2])      # [10, 30, 50]               every second element
print(numbers[::-1])     # [60, 50, 40, 30, 20, 10]   reversed
print(numbers[:3])       # [10, 20, 30]               the first three
print(numbers[-2:])      # [50, 60]                   the last two
print(numbers[2:100])    # [30, 40, 50, 60]           no error when going past the end
print(numbers[3:3])      # []                         an empty slice
```

### A slice is a copy

A slice creates a **new list**. Leaving out both start and stop makes a copy of the whole list. Changing the copy does not change the original:

```python
copy = numbers[:]
copy[0] = 99

print(numbers)           # [10, 20, 30, 40, 50, 60]
print(copy)              # [99, 20, 30, 40, 50, 60]
```

---

## 12. Summary table

| Task | Syntax | Example result |
|------|--------|----------------|
| Create a list | `[a, b, c]` | `['Nmap', 'Wireshark', 'Burp Suite']` |
| Create from an iterable | `list('abc')` | `['a', 'b', 'c']` |
| Get an element | `my_list[0]` | `'Nmap'` |
| Get the last element | `my_list[-1]` | `'Burp Suite'` |
| Number of elements | `len(my_list)` | `3` |
| Update an element | `my_list[0] = 'x'` | list changes |
| Remove an element | `del my_list[1]` | list shrinks |
| Check membership | `'Nmap' in my_list` | `True` |
| Nested access | `member[2][1]` | `'Go'` |
| Unpack | `a, b, c = my_list` | three variables |
| Unpack the rest | `a, *rest = my_list` | `rest` is a list |
| Slice | `my_list[1:4]` | a new list |
| Slice with step | `my_list[1::2]` | every second element |

---

## 13. Errors to recognize

| Error | Cause | Example |
|-------|-------|---------|
| `IndexError` | An index outside the list | `languages[10]` |
| `ValueError` | Wrong number of variables when unpacking | `a, b = person` |
| `TypeError` | Trying to change a string like a list | `text[0] = 'z'` |

---

## 14. Why this matters in cybersecurity

- Storing a **list of ports, IP addresses, usernames or passwords** to check one by one.
- Keeping the **results** of a scan or the lines of a **log file**.
- **Unpacking** values, such as splitting a log entry into date, IP and action.
- **Slicing** to take the first few results or the last entries of a log.
- Checking whether an item is in a **blocklist** or **allowlist** with `in`.
- Nested lists for **tables of data**, such as a list of `[ip, port, status]` entries.