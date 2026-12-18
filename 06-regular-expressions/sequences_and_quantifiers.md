# Special Sequences and Quantifiers


## 1. Special sequences

A **special sequence** is a backslash `\` followed by a character. It has a **special meaning** in a pattern.

| Sequence | Matches |
|----------|---------|
| `\d` | Any **digit** (`0` to `9`) |
| `\w` | Any **word character**: letters, digits and the underscore `_` |
| `\s` | Any **whitespace**: a space, a tab or a new line |
| `\D` | Any character that is **not** a digit |
| `\W` | Any character that is **not** a word character |
| `\S` | Any character that is **not** whitespace |

The uppercase versions are the **opposite** of the lowercase ones.

```python
import re

text = 'Ticket A7 opened on 2026-03-14 by user_09'

print(re.search(r'\d', text))
# <re.Match object; span=(8, 9), match='7'>

print(re.search(r'\D', text))
# <re.Match object; span=(0, 1), match='T'>

print(re.search(r'\s', text))
# <re.Match object; span=(6, 7), match=' '>
```

`re.search()` returns only the **first** match. Each of these patterns matches a **single character**.

---

## 2. Raw strings

Python strings also use a backslash for **escape sequences**, such as `\n` (new line) and `\t` (tab):

```python
print('Name:\tSara')     # Name:    Sara
```

So a backslash in a normal string can be **changed by Python** before `re` sees it. That can change your pattern or show a warning.

A **raw string** has the letter `r` (or `R`) before the opening quote. It treats backslashes as **plain characters**.

```python
print(r'Name:\tSara')    # Name:\tSara
```

**Good practice: always write regex patterns as raw strings.**

```python
print(re.search(r'\d', 'Host web07'))
# <re.Match object; span=(8, 9), match='0'>
```

---

## 3. Quantifiers

A **quantifier** says **how many times** the character or sequence before it can repeat.

| Quantifier | Meaning |
|------------|---------|
| `+` | **One or more** times |
| `*` | **Zero or more** times |
| `?` | **Zero or one** time (makes it optional) |
| `{n}` | **Exactly** `n` times |
| `{n,m}` | From `n` to `m` times |

### `+`: one or more

`\d` matches a single digit, but `\d+` matches **digits in a row**:

```python
print(re.search(r'\d+', 'Host web07'))
# <re.Match object; span=(8, 10), match='07'>
```

```python
print(re.search(r'\w+', 'user_09 ok'))
# <re.Match object; span=(0, 7), match='user_09'>
```

### `*`: zero or more

The character can be **missing**, or repeated any number of times:

```python
print(re.search(r'ye*s', 'she said yeeees!'))
# <re.Match object; span=(9, 15), match='yeeees'>

print(re.search(r'ye*s', 'ys'))
# <re.Match object; span=(0, 2), match='ys'>
```

The difference from `+` is that `ye+s` needs **at least one** `e`:

```python
print(re.search(r'ye+s', 'ys'))     # None
print(re.search(r'ye+s', 'yes'))    # <re.Match object; span=(0, 3), match='yes'>
```

### `?`: optional

The character can appear **once or not at all**:

```python
print(re.search(r'e-?mail', 'send e-mail'))
# <re.Match object; span=(5, 11), match='e-mail'>

print(re.search(r'e-?mail', 'send email'))
# <re.Match object; span=(5, 10), match='email'>
```

### `{n}`: an exact number

```python
print(re.search(r'\d{4}', 'Ticket 42, opened in 2026'))
# <re.Match object; span=(21, 25), match='2026'>
```

### `{n,m}`: a range

```python
print(re.search(r'\d{2,4}', 'id 12345'))
# <re.Match object; span=(3, 7), match='1234'>
```

It takes **as many as possible**, up to the maximum (here 4 digits), not just the minimum.

---

## 4. Combining everything

A pattern can mix **literal characters**, **special sequences** and **quantifiers**.

```python
print(re.search(r'\d{3}-\d{4}', 'call 555-0199 now'))
# <re.Match object; span=(5, 13), match='555-0199'>
```

This matches 3 digits, a dash, then 4 digits.

It can also use a **flag**. The pattern `r'\d+ attempts'` matches one or more digits, a space and the word `attempts`. With `re.IGNORECASE`, the letters can be uppercase or lowercase.

```python
msg = 'You had 12 ATTEMPTS left'

print(re.search(r'\d+ attempts', msg, re.IGNORECASE))
# <re.Match object; span=(8, 19), match='12 ATTEMPTS'>

print(re.search(r'\d+ attempts', msg))
# None
```

Without the flag, `ATTEMPTS` does not match `attempts`.

---

## 5. Summary table

| Pattern | Meaning | Example match |
|---------|---------|---------------|
| `\d` | One digit | `7` |
| `\d+` | One or more digits | `42` |
| `\w+` | One or more word characters | `user_09` |
| `\s+` | One or more whitespace characters | a space, a tab, a new line |
| `ye*s` | `y`, zero or more `e`, `s` | `ys`, `yeeees` |
| `e-?mail` | The `-` is optional | `email`, `e-mail` |
| `\d{4}` | Exactly 4 digits | `2026` |
| `\d{2,4}` | 2 to 4 digits | `1234` |
| `\d{3}-\d{4}` | 3 digits, a dash, 4 digits | `555-0199` |

---

## 6. Why this matters in cybersecurity

- **Finding numbers** in logs, such as port numbers, status codes or years, with `\d+`.
- **Checking a format**, such as a phone number or a date, with `{n}` and `{n,m}`.
- **Matching usernames**, which are usually word characters, with `\w+`.
- **Handling spelling variations** with `?`, such as `email` and `e-mail`.
- **Writing patterns as raw strings** so backslashes are not changed by Python.