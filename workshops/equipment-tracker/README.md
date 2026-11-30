# Lab Equipment Tracker Workshop

A workshop Equipment Tracker Workshop.The program tracks a lab's equipment (laptops, cables and routers), shows the stock, lends out a laptop and updates the inventory.

It practices writing reusable functions and understanding local and global scope.

## What changed from the original workshop

| Original (kitchen) | This version (tech lab) |
|--------------------|-------------------------|
| `available_eggs` = `1` | `available_laptops` = `2` |
| `available_flour` = `2` | `available_cables` = `5` |
| `available_sugar` = `3` | `available_routers` = `3` |
| `check_kitchen_stock()` | `check_lab_stock()` |
| `use_eggs(available_eggs, eggs_to_use)` | `use_laptops(available_laptops, laptops_to_use)` |
| `make_fried_egg(available_eggs)` | `lend_laptop(available_laptops)` |
| `has_enough_eggs` | `has_enough_laptops` |
| `Made a fried egg. Yummy!` | `Lent a laptop. Done!` |

> Note: the freeCodeCamp workshop checks for the original names and messages, so it would not accept this version. This version is for my own practice and for this repo.

## Topics covered in this workshop

| Topic | Used in steps |
|-------|---------------|
| Global variables | 1 |
| Defining a function with `def` | 2, 6, 12 |
| The `pass` placeholder | 2, 6, 12 |
| Local variables inside a function | 3 |
| Reading global variables inside a function | 3, 4 |
| `print()` with f-strings | 4, 9 |
| Calling a function | 5, 10, 16, 17 |
| Parameters and arguments (positional) | 6, 10 |
| Name shadowing | 6 |
| `if` statements and comparison operators | 7, 13 |
| `return` to exit a function early | 8 |
| `return` to send a value back | 9, 15 |
| A returned value does not update a global variable | 11 |
| A function calling another function | 12, 14 |
| Boolean variables from comparisons (`>=`) | 13 |
| `if...else` inside a function | 14 |
| Updating a global variable with a returned value | 16 |

## What I built

A small inventory system made of three functions:

| Function | What it does |
|----------|--------------|
| `check_lab_stock()` | Reads the global equipment variables and prints the stock |
| `use_laptops(available_laptops, laptops_to_use)` | Checks whether enough laptops exist, and returns the number left |
| `lend_laptop(available_laptops)` | Checks for a free laptop, uses it, and returns the updated count |

## Files

| File | Description |
|------|-------------|
| `equipment_tracker.py` | The final program |
| `README.md` | Notes on the 17 steps (this file) |

## How to run

```
python equipment_tracker.py
```

## Output

```
The lab has 10 total items:
- 2 laptops
- 5 cables
- 3 routers
1 laptop(s) used out of 2 available.
2
1 laptop(s) used out of 2 available.
Lent a laptop. Done!
The lab has 9 total items:
- 1 laptops
- 5 cables
- 3 routers
```

The first stock check shows 2 laptops. The last stock check shows 1 laptop, so the global inventory was updated. The lines in the middle show an important point about scope, explained in steps 10 to 16.

---

## The 17 steps

### Part 1: Global data and the first function (steps 1 to 5)

**Step 1: Create the global data.**
Variables created outside any function have **global scope**.

```python
available_laptops = 2
available_cables = 5
available_routers = 3
```

**Step 2: Define an empty function.**
A function is defined with `def`, a name, parentheses and a colon. The body must be indented. `pass` does nothing and is a placeholder so that Python does not raise a `SyntaxError`.

```python
def check_lab_stock():
    pass
```

**Step 3: Local variables and reading globals.**
Variables created inside a function have **local scope**, so they can only be used inside that function. But a function **can read** global variables. Replaced `pass` with a local variable that adds up three global ones.

```python
def check_lab_stock():
    total_items = available_laptops + available_cables + available_routers
```

**Step 4: Display the inventory.**
Added four `print()` calls with f-strings inside the function.

```python
def check_lab_stock():
    total_items = available_laptops + available_cables + available_routers
    print(f'The lab has {total_items} total items:')
    print(f'- {available_laptops} laptops')
    print(f'- {available_cables} cables')
    print(f'- {available_routers} routers')
```

**Step 5: Call the function.**
Python reads the `def` block and remembers the function, but it does **not** run the code inside until the function is called.

```python
check_lab_stock()
```

```
The lab has 10 total items:
- 2 laptops
- 5 cables
- 3 routers
```

### Part 2: A function with parameters (steps 6 to 9)

**Step 6: Parameters and name shadowing.**
Parameters are placeholders for the data passed in when the function is called. Created an empty function with two parameters.

```python
def use_laptops(available_laptops, laptops_to_use):
    pass
```

The first parameter has the **same name as a global variable**. Inside the function, Python uses the local parameter instead of the global one. This is called **name shadowing**.

**Step 7: Check if there are enough laptops.**
Used an `if` statement with the greater than operator.

```python
def use_laptops(available_laptops, laptops_to_use):
    if laptops_to_use > available_laptops:
        print('The lab does not have enough laptops.')
```

**Step 8: Stop early with `return`.**
When a function reaches a `return` statement, it **stops immediately** and passes the value back to where it was called. If there are not enough laptops, the function returns the number it was given and does nothing else.

```python
    if laptops_to_use > available_laptops:
        print('The lab does not have enough laptops.')
        return available_laptops
```

**Step 9: Process the data and return a new value.**
If the `if` condition is false, the function skips the block and carries on. Outside the `if` block, it prints a message and returns the **remaining** number of laptops.

```python
def use_laptops(available_laptops, laptops_to_use):
    if laptops_to_use > available_laptops:
        print('The lab does not have enough laptops.')
        return available_laptops
    print(f'{laptops_to_use} laptop(s) used out of {available_laptops} available.')
    return available_laptops - laptops_to_use
```

### Part 3: Calling it and the scope surprise (steps 10 and 11)

**Step 10: Call the function with arguments.**
The values passed in the call are **arguments**. They are matched to the parameters by position, so the global `available_laptops` goes to the first parameter and `1` goes to `laptops_to_use`.

```python
use_laptops(available_laptops, 1)
```

```
1 laptop(s) used out of 2 available.
```

**Step 11: Predict the global value.**
Parameters are local variables, and returning a value does **not** update the global variable that was passed in. The returned number was not stored anywhere, so the global variable is unchanged.

```python
print(available_laptops)
```

```
2
```

The output is still `2`.

### Part 4: Functions calling functions (steps 12 to 15)

**Step 12: A function that calls another function.**
A function can call another function and use the value it returns. Created an empty function that takes the laptop count as its only parameter.

```python
def lend_laptop(available_laptops):
    pass
```

**Step 13: Check for a free laptop.**
A comparison gives a boolean (`True` or `False`), which can be stored in a variable.

```python
def lend_laptop(available_laptops):
    has_enough_laptops = available_laptops >= 1
```

**Step 14: Use the returned value.**
This time the returned value is **captured** by assigning it to a variable, so the function's local laptop count is updated.

```python
def lend_laptop(available_laptops):
    has_enough_laptops = available_laptops >= 1
    if has_enough_laptops:
        available_laptops = use_laptops(available_laptops, 1)
        print('Lent a laptop. Done!')
    else:
        print('Could not lend a laptop. Not enough laptops!')
```

**Step 15: Return the updated count.**
Returned the local count at the bottom of the function, **not indented** inside the `if` or `else` blocks, so it runs in both cases.

```python
    return available_laptops
```

### Part 5: Updating the global inventory (steps 16 and 17)

**Step 16: Assign the result back to the global variable.**
When the global variable is passed in, the local parameter initially refers to the same integer. The assignment inside the function reassigns **only the local parameter**, not the global variable, which still refers to `2`. To really update the inventory, the returned value must be assigned back to the **global** variable.

```python
available_laptops = lend_laptop(available_laptops)
```

```
1 laptop(s) used out of 2 available.
Lent a laptop. Done!
```

**Step 17: Check the stock again.**

```python
check_lab_stock()
```

```
The lab has 9 total items:
- 1 laptops
- 5 cables
- 3 routers
```

The number of laptops went from 2 to 1.

---

## How the data flows

```
global available_laptops = 2
        |
        |  passed as an argument
        v
lend_laptop(available_laptops)          local parameter = 2
        |
        |  passed as an argument
        v
use_laptops(available_laptops, 1)       local parameter = 2, returns 2 - 1 = 1
        |
        |  returned value is stored in the local variable
        v
lend_laptop returns 1
        |
        |  returned value is stored in the global variable
        v
global available_laptops = 1
```

At every step the value is **passed in** and **returned out**. The global variable only changes when the returned value is assigned back to it.

---

## Testing different inputs

I tested the functions with different values.

| Call | Printed message | Returned value |
|------|-----------------|----------------|
| `use_laptops(2, 5)` | `The lab does not have enough laptops.` | `2` |
| `use_laptops(2, 2)` | `2 laptop(s) used out of 2 available.` | `0` |
| `use_laptops(2, 0)` | `0 laptop(s) used out of 2 available.` | `2` |
| `lend_laptop(0)` | `Could not lend a laptop. Not enough laptops!` | `0` |
| `lend_laptop(1)` | `1 laptop(s) used out of 1 available.` then `Lent a laptop. Done!` | `0` |
| `lend_laptop(3)` | `1 laptop(s) used out of 3 available.` then `Lent a laptop. Done!` | `2` |
