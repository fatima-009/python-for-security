# Useful Functions in the `re` Module


## 1. Overview

So far `re.search()` was used to find a pattern **anywhere** in a string. The `re` module has more functions for working with patterns:

| Function | What it does | Returns |
|----------|--------------|---------|
| `re.search()` | Finds the first match **anywhere** | Match object or `None` |
| `re.match()` | Matches only at the **beginning** | Match object or `None` |
| `re.fullmatch()` | Matches the **whole string** | Match object or `None` |
| `re.findall()` | Finds **all** matches | A list of strings |
| `re.sub()` | **Replaces** matches | A new string |

```python
import re
```

---

## 2. `re.match()`

`match()` works like `search()`, but it only looks **at the start** of the string.

```python
print(re.match(r'\d+', '443 open'))
# <re.Match object; span=(0, 3), match='443'>

print(re.match(r'\d+', 'port: 443'))
# None
```

The second string contains digits, so `re.search()` would find them. But it does **not start** with digits, so `re.match()` returns `None`.

```python
print(re.search(r'\d+', 'port: 443'))
# <re.Match object; span=(6, 9), match='443'>
```

---

## 3. `re.fullmatch()`

The pattern `r'\d+:\d+'` means digits, a colon, then digits. It has the shape of a time like `22:45`.

To check that input is a time **and nothing else**, `search()` has a problem:

```python
user_input = '22:45hrs'

print(re.search(r'\d+:\d+', user_input))
# <re.Match object; span=(0, 5), match='22:45'>
```

It still matches, because `search()` ignores extra characters around the match. `re.match()` has the same problem, because the string **starts** with a valid time.

When **validating data**, the **whole string** should follow the pattern. Use `fullmatch()`. It returns a match only if the pattern matches the **entire string**.

```python
print(re.fullmatch(r'\d+:\d+', '22:45hrs'))
# None

print(re.fullmatch(r'\d+:\d+', '22:45'))
# <re.Match object; span=(0, 5), match='22:45'>
```

Extra example: validating a username that has only word characters.

```python
print(bool(re.fullmatch(r'\w+', 'user_09')))    # True
print(bool(re.fullmatch(r'\w+', 'user 09')))    # False (the space is not a word character)
```

### Comparing the three

| String | `search` | `match` | `fullmatch` |
|--------|----------|---------|-------------|
| `'22:45'` | match | match | match |
| `'22:45hrs'` | match | match | `None` |
| `'at 22:45'` | match | `None` | `None` |

(Pattern: `r'\d+:\d+'`.)

---

## 4. `re.findall()`

`search()`, `match()` and `fullmatch()` give **at most one match**. `findall()` returns **all matches** as a **list of strings**.

```python
scan = 'SSH uses 22, HTTP uses 80, and HTTPS uses 443.'

print(re.findall(r'\d+', scan))
# ['22', '80', '443']
```

If nothing matches, it returns an **empty list** (not `None`):

```python
print(re.findall(r'\d+', 'No ports here'))
# []
```

---

## 5. `re.sub()`

`sub(pattern, replacement, string)` **replaces every match** and returns a **new string**. The original string is not changed.

```python
msg = 'Card number is 4111 2222 3333'

print(re.sub(r'\d', '#', msg))
# Card number is #### #### ####
```

### The `count` parameter

`count` limits **how many matches** are replaced:

```python
print(re.sub(r'\d', '#', msg, count=4))
# Card number is #### 2222 3333
```

### The `flags` parameter

`sub()` accepts flags such as `re.IGNORECASE`:

```python
text = 'Admin and admin'

print(re.sub('admin', 'user', text, flags=re.IGNORECASE))
# user and user
```

### Use keyword arguments for `count` and `flags`

Always pass `count` and `flags` **as keyword arguments**. The fourth positional argument is `count`, not `flags`. So `re.IGNORECASE` there is treated as a count:

```python
print(re.sub('admin', 'user', text, re.IGNORECASE))
# Admin and user
```

The flag was ignored, so `Admin` was not matched. Python also shows a `DeprecationWarning` for this.

---

## 6. Flags with the other functions (extras)

The other functions accept a flag as the **third argument**:

```python
print(re.match('admin', text, re.I))
# <re.Match object; span=(0, 5), match='Admin'>

print(re.findall('admin', text, re.I))
# ['Admin', 'admin']
```

---

## 7. Summary table

| Function | Example | Result |
|----------|---------|--------|
| `re.match(r'\d+', '443 open')` | Pattern at the start | Match `'443'` |
| `re.match(r'\d+', 'port: 443')` | Pattern not at the start | `None` |
| `re.fullmatch(r'\d+:\d+', '22:45')` | Whole string fits | Match `'22:45'` |
| `re.fullmatch(r'\d+:\d+', '22:45hrs')` | Extra characters | `None` |
| `re.findall(r'\d+', scan)` | All matches | `['22', '80', '443']` |
| `re.findall(r'\d+', 'No ports here')` | No matches | `[]` |
| `re.sub(r'\d', '#', msg)` | Replace all matches | A new string |
| `re.sub(r'\d', '#', msg, count=4)` | Replace the first 4 | A new string |
| `re.sub('admin', 'user', text, flags=re.IGNORECASE)` | Ignore case | A new string |

---

## 8. Why this matters in cybersecurity

- **Validating input** with `fullmatch()`, so nothing extra is hidden around a value.
- **Extracting every IP address, port or hash** from a log with `findall()`.
- **Hiding sensitive data**, such as card numbers or passwords, in a log with `sub()`.
- **Checking the start of a line** (for example a log level or a date) with `match()`.