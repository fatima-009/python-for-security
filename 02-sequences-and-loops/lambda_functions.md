# Lambda Functions


## 1. Regular function vs lambda

So far, functions were defined with the `def` keyword:

```python
def cube(n):
    return n ** 3

print(cube(3))    # 27
```

A **lambda function** is an **anonymous inline function**. It has **no name**. It is useful with **higher-order functions** (functions that take another function as an argument), such as `map()` and `filter()`.

The same function as a lambda:

```python
lambda n: n ** 3
```

---

## 2. Syntax

```python
lambda parameters: expression
```

- It starts with the `lambda` keyword.
- Then come the **parameters**, then a colon `:`.
- Then **one expression**. Its value is **returned automatically**, so there is **no `return` keyword**.

```python
print((lambda n: n ** 3)(3))        # 27
print((lambda a, b: a + b)(4, 5))   # 9
print((lambda: 'hi')())             # hi
```

A lambda can have several parameters, or none. A lambda is a function object like any other (`type()` gives `<class 'function'>`), and its name is `<lambda>`.

---

## 3. Lambda with `filter()`

`filter()` needs a function that returns `True` or `False`. A lambda is a short way to write it inline.

```python
nums = [3, 8, 11, 14, 20, 25]

even_numbers = list(filter(lambda x: x % 2 == 0, nums))
print(even_numbers)    # [8, 14, 20]
```

```python
ports = [22, 80, 443, 3306, 8080]

print(list(filter(lambda p: p > 1023, ports)))    # [3306, 8080]
```

---

## 4. Lambda with `map()`

```python
print(list(map(lambda x: x * 10, nums)))
# [30, 80, 110, 140, 200, 250]

print(list(map(lambda p: p + 1, ports)))
# [23, 81, 444, 3307, 8081]
```

---

## 5. Lambda with `sorted()` (extra)

`sorted()` has a `key` argument that takes a function. A lambda is often used here:

```python
words = ['admin', 'ip', 'password', 'ssh']
print(sorted(words, key=lambda w: len(w)))
# ['ip', 'ssh', 'admin', 'password']
```

Sorting a list of tuples **by the second item**:

```python
pairs = [('ssh', 22), ('https', 443), ('http', 80)]

print(sorted(pairs, key=lambda p: p[1]))
# [('ssh', 22), ('http', 80), ('https', 443)]

print(sorted(pairs, key=lambda p: p[1], reverse=True))
# [('https', 443), ('http', 80), ('ssh', 22)]
```

---

## 6. Conditional expression inside a lambda (extra)

A lambda can only hold **one expression**, but a conditional expression (`a if condition else b`) is an expression, so it works. No `return`, no `if` block, and no multiple statements.

```python
label = lambda x: 'big' if x > 100 else 'small'

print(label(250))    # big
print(label(5))      # small
```

(This variable assignment is only to show the syntax. See the next section for why it is not good practice.)

Writing `return` inside a lambda is an error, because the value is returned automatically:

```python
(lambda x: return x)(1)
# SyntaxError: invalid syntax
```

---

## 7. Best practices

### Do not assign a lambda to a variable

```python
cube = lambda x: x ** 3
cubed = list(map(cube, nums[:3]))
print(cubed)    # [27, 512, 1331]
```

This works, but it **defeats the purpose** of an anonymous function. If a function needs a name, use a regular `def` function:

```python
def cube(n):
    return n ** 3

cubed = list(map(cube, nums[:3]))
print(cubed)    # [27, 512, 1331]
```

(A lambda assigned to a variable still shows its name as `<lambda>` in error messages, which makes debugging harder.)

### Do not write hard-to-read lambdas

```python
result = (lambda x: (x**2 + 3*x - 2) if x > 0 else (x**3 - x + 5))(4)
print(result)    # 26
```

It runs and gives the right answer, but it is **hard to read**. A regular function with `if` / `else` is better:

```python
def calculate_expression(x):
    if x > 0:
        return x**2 + 3*x - 2
    else:
        return x**3 - x + 5

print(calculate_expression(4))     # 26
print(calculate_expression(-2))    # -1
```

---

## 8. When to use which

| Use a **lambda** when | Use a **regular function** when |
|-----------------------|---------------------------------|
| It is a **single inline expression** | The logic is **longer or more complex** |
| It is passed straight into `map()`, `filter()` or `sorted()` | You need a **name**, to call it more than once |
| You use it **once** | You need several statements, such as `if` / `else` blocks or loops |

---

## 9. Summary table

| Item | Syntax | Example |
|------|--------|---------|
| Regular function | `def name(params): return value` | `def cube(n): return n ** 3` |
| Lambda | `lambda params: expression` | `lambda n: n ** 3` |
| With `filter()` | `filter(lambda x: condition, items)` | `filter(lambda p: p > 1023, ports)` |
| With `map()` | `map(lambda x: expression, items)` | `map(lambda p: p + 1, ports)` |
| With `sorted()` | `sorted(items, key=lambda x: ...)` | `sorted(pairs, key=lambda p: p[1])` |

---

## 10. Why this matters in cybersecurity

- **Filtering** scan results with one short line, such as only ports above `1023`.
- **Sorting** findings by a field, such as the severity or the port number.
- **Transforming** every item in a list, such as normalizing usernames to lowercase.
- Keeping **small helper code** short, while moving complex logic into named functions.