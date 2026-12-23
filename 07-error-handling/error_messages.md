# Common Error Messages in Python


## 1. Why error messages matter

Errors are normal when writing code. The **error message** tells you **what went wrong** and **where**, if you know how to read it. Instead of guessing, **read the message carefully**.

Errors happen when:

- Python **does not understand** your code (the syntax is wrong), or
- your **logic does not match the data** you are working with.

The five common errors in this lecture:

| Error | Raised when |
|-------|-------------|
| `SyntaxError` | The code does not follow Python's syntax rules |
| `NameError` | A name (variable) is not defined |
| `TypeError` | An operation is used on the wrong data type |
| `IndexError` | An index is out of range |
| `AttributeError` | A method or attribute does not exist for that type |

---

## 2. Reading a traceback

When an error happens in a script, Python prints a **traceback**:

```python
ports = [22, 80, 443]
print(ports[7])
```

```
Traceback (most recent call last):
  File "scan.py", line 2, in <module>
    print(ports[7])
          ~~~~~^^^
IndexError: list index out of range
```

| Part | Meaning |
|------|---------|
| `File "scan.py", line 2` | **Where** the error happened (file and line number) |
| `print(ports[7])` | The line of code that failed |
| `IndexError` | The **type** of error |
| `list index out of range` | The **message**: what went wrong |

The **last line** is the most useful. Read it first, then go to the line number.

---

## 3. `SyntaxError`

The code **breaks the syntax rules**, so Python cannot even start running it.

```python
print("Scan complete"
# SyntaxError: '(' was never closed
```

The closing parenthesis is missing. Other common causes:

```python
if True
    print(1)
# SyntaxError: expected ':'
```

Typical causes: a missing `)`, a missing `:` after `if`, `for` or `def`, and an unclosed quote.

### `IndentationError` (extra)

This is a type of `SyntaxError`. It happens when the indentation is wrong:

```python
for port in [22, 80]:
print(port)
# IndentationError: expected an indented block after 'for' statement on line 1
```

---

## 4. `NameError`

A name is **not defined**. Python cannot find a variable (or function) with that name.

```python
print(target_ip)
# NameError: name 'target_ip' is not defined
```

Typical causes: the variable was never created, it was **misspelled**, it is used **before** it is defined, or it is out of **scope**.

---

## 5. `TypeError`

An operation is used on **incompatible data types**.

```python
22 + "22"
# TypeError: unsupported operand type(s) for +: 'int' and 'str'
```

An integer and a string cannot be added. Convert one of them first: `str(22) + "22"` or `22 + int("22")`.

More examples (extras):

```python
len(5)
# TypeError: object of type 'int' has no len()

int([1])
# TypeError: int() argument must be a string, a bytes-like object or a real number, not 'list'
```

---

## 6. `IndexError`

An index is **out of bounds**.

```python
ports = [22, 80, 443]
print(ports[7])
# IndexError: list index out of range
```

The list has three items, so the valid indexes are `0` to `2` (and `-1` to `-3`).

---

## 7. `AttributeError`

A method or property **does not exist** for that data type.

```python
port = 443
port.append(8080)
# AttributeError: 'int' object has no attribute 'append'
```

An `int` has no `append()` method. That method belongs to lists.

```python
"abc".push("d")
# AttributeError: 'str' object has no attribute 'push'
```

The message names the **type** (`'str'`) and the **missing attribute** (`'push'`).

---

## 8. Other errors you will meet (extras)

| Error | Example | Message |
|-------|---------|---------|
| `KeyError` | `{"host": 1}["port"]` | `KeyError: 'port'` |
| `ValueError` | `int("abc")` | `invalid literal for int() with base 10: 'abc'` |
| `ZeroDivisionError` | `10 / 0` | `division by zero` |
| `FileNotFoundError` | `open("missing.txt")` | `[Errno 2] No such file or directory: 'missing.txt'` |
| `ModuleNotFoundError` | `import notamodule` | `No module named 'notamodule'` |
| `UnboundLocalError` | Reading a local variable before it gets a value | `cannot access local variable 'x' where it is not associated with a value` |

The difference between `TypeError` and `ValueError`: with `int([1])` the **type** is wrong (a list), but with `int("abc")` the type is fine (a string) and the **value** is wrong.