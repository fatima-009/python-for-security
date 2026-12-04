# Loops in Python


## 1. What is a loop?

A **loop** repeats a block of code. Python has two kinds: **`for`** loops and **`while`** loops.

---

## 2. `for` loops

A `for` loop goes through an **iterable** one item at a time.

```python
tools = ['Nmap', 'Nikto', 'Hydra', 'John']

for tool in tools:
    print(tool)
```

```
Nmap
Nikto
Hydra
John
```

`tool` is the loop variable. It holds the current item on each pass.

### Indentation is required

The loop body must be **indented**. Without indentation, Python raises an `IndentationError`:

```python
for tool in tools:
print(tool)
# IndentationError: expected an indented block after 'for' statement on line 1
```

### Other iterables

Any iterable works, such as a string. Looping over a string gives **one character at a time**.

```python
for ch in 'scan':
    print(ch)
```

```
s
c
a
n
```

---

## 3. Nested `for` loops

A loop can be placed **inside another loop**. For each item of the outer loop, the inner loop runs completely.

```python
kinds = ['TCP', 'UDP']
ports = [22, 80, 443]

for kind in kinds:
    for port in ports:
        print(kind, port)
```

```
TCP 22
TCP 80
TCP 443
UDP 22
UDP 80
UDP 443
```

---

## 4. `while` loops

A `while` loop repeats **as long as its condition is `True`**, and stops when it becomes `False`. Here is a guessing game:

```python
secret_number = 4
guess = 0

while guess != secret_number:
    guess = int(input('Guess the number (1-5): '))
    if guess != secret_number:
        print('Wrong! Try again.')

print('You got it!')
```

Example run (the numbers after the colon are typed by the user):

```
Guess the number (1-5): 2
Wrong! Try again.
Guess the number (1-5): 5
Wrong! Try again.
Guess the number (1-5): 4
You got it!
```

How it works:

- `input()` returns a **string**, so `int()` converts it to a number before comparing.
- `guess` starts at `0`, so the loop runs at least once.
- When the guess equals `secret_number`, the condition becomes `False` and the loop ends.

If the condition never becomes `False`, the loop runs forever (an **infinite loop**), so make sure something inside the loop changes the condition.

---

## 5. `break` and `continue`

### `break`: stop the loop

`break` **ends the loop immediately**.

```python
users = ['admin', 'root', 'guest']

for user in users:
    if user == 'root':
        break
    print(user)
```

```
admin
```

At `'root'` the loop stops, so `'root'` and `'guest'` are never printed.

### `continue`: skip one iteration

`continue` **skips the rest of the current pass** and moves to the next item.

```python
for user in users:
    if user == 'root':
        continue
    print(user)
```

```
admin
guest
```

Only `'root'` is skipped, and the loop carries on.

---

## 6. The `else` clause on a loop

Both `for` and `while` loops can have an `else` block. It runs **only if the loop was not ended by `break`**, meaning the loop finished normally.

```python
words = ['dry', 'login', 'crypt', 'gym', 'exploit']

for word in words:
    for letter in word:
        if letter.lower() in 'aeiou':
            print(f"'{word}' contains the vowel '{letter}'")
            break
    else:
        print(f"'{word}' has no vowels")
```

```
'dry' has no vowels
'login' contains the vowel 'o'
'crypt' has no vowels
'gym' has no vowels
'exploit' contains the vowel 'e'
```

How it works:

- The inner loop checks each letter of the word.
- On the first vowel, it prints a message and **breaks**, so the `else` is skipped.
- If no vowel is found, the inner loop finishes without a `break`, so the `else` runs.

The `else` also works with `while`:

```python
n = 3
while n > 0:
    print(n)
    n -= 1
else:
    print('liftoff')
```

```
3
2
1
liftoff
```

---

## 7. Summary table

| Keyword | What it does |
|---------|--------------|
| `for item in iterable:` | Repeats once for each item |
| `while condition:` | Repeats while the condition is `True` |
| Nested loops | The inner loop runs fully for each outer item |
| `break` | Ends the loop immediately |
| `continue` | Skips to the next iteration |
| `else` | Runs only if the loop was **not** ended by `break` |

---

## 8. Why this matters in cybersecurity

- **Looping over ports, IPs or usernames** to check each one.
- **Reading a log** line by line to find suspicious entries.
- **Retrying** an action with a `while` loop until it succeeds.
- **`break`** to stop as soon as a match is found, such as a valid login.
- **`for...else`** to report that nothing was found after checking everything.