# Regular Expressions Basics


## 1. What is a regular expression?

A **regular expression** (or **regex**) is a **pattern** used to match a sequence of characters in text.

The `in` operator only checks for an **exact substring**. Regex is for when you do not know the exact text, only its **shape**. For example:

- A string that starts with letters followed by digits.
- A username made only of allowed characters.

Regex is commonly used for **validating input**, **searching through text** and **extracting information** from strings.

---

## 2. The `re` module

Regex in Python needs the `re` module, which is part of the standard library:

```python
import re
```

---

## 3. Literal patterns

The simplest pattern is a **literal pattern**: characters that must appear **exactly as written**. The pattern `'root'` matches the letters `r`, `o`, `o`, `t` one after the other.

---

## 4. `re.search()`

`re.search(pattern, string)` looks for the pattern **anywhere in the string**. The pattern is the first argument and the string is the second.

```python
import re

log = 'Failed login for root from 10.0.0.5'
print(re.search('root', log))
# <re.Match object; span=(17, 21), match='root'>
```

When the pattern is found, it returns a **match object**. Printing it shows two things:

- `match='root'` is the **text that matched**.
- `span=(17, 21)` is the **location**. The match starts at index `17` and ends right **before** index `21`.

---

## 5. The match object: `group()` and `span()`

```python
result = re.search('root', log)

print(result.group())    # root
print(result.span())     # (17, 21)
```

| Method | Returns |
|--------|---------|
| `group()` | The matched text |
| `span()` | A tuple `(start, end)`, where `end` is not included |

Extras: `start()` and `end()` return the two numbers separately, and they work like slice indexes:

```python
print(result.start(), result.end())       # 17 21
print(log[result.start():result.end()])   # root
```

---

## 6. No match returns `None`

If the pattern is not found, `re.search()` returns **`None`**.

```python
print(re.search('admin', log))    # None
```

So a match object counts as **truthy** and `None` as **falsy**. This allows a simple check:

```python
if re.search('Failed', log):
    print('suspicious')
```

Be careful: calling `group()` on `None` raises an error.

```python
re.search('admin', log).group()
# AttributeError: 'NoneType' object has no attribute 'group'
```

Always check for `None` first.

---

## 7. Case sensitivity and flags

Matching is **case sensitive** by default, so `'Root'` does not match `root`.

```python
print(re.search('Root', log))    # None
```

A **flag** changes how the pattern is matched. It is passed as the **third argument**. The `re.IGNORECASE` flag treats uppercase and lowercase letters as the same.

```python
print(re.search('Root', log, re.IGNORECASE))
# <re.Match object; span=(17, 21), match='root'>
```

`re.I` is a short form of `re.IGNORECASE`.

---

## 8. Only the first match (extra)

`re.search()` returns **only the first match**, even if the pattern appears more than once.

```python
print(re.search('o', 'foo boo'))
# <re.Match object; span=(1, 2), match='o'>
```

---

## 9. Summary table

| Item | What it does | Example |
|------|--------------|---------|
| `import re` | Loads the regex module | |
| `re.search(pattern, text)` | Finds the first match anywhere in the text | `re.search('root', log)` |
| Match object | Returned when a match is found | `<re.Match object; span=(17, 21), match='root'>` |
| `.group()` | The matched text | `'root'` |
| `.span()` | Start and end position | `(17, 21)` |
| `None` | Returned when there is no match | `re.search('admin', log)` |
| `re.IGNORECASE` | Flag for case-insensitive matching | `re.search('Root', log, re.IGNORECASE)` |

---

## 10. Why this matters in cybersecurity

- **Searching logs** for words such as `Failed` or `root`.
- **Finding patterns** such as IP addresses, emails or hashes in text.
- **Validating input**, such as checking a username before using it.
- **Extracting data** from large amounts of text quickly.