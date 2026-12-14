# The Standard Library and Importing Modules


## 1. Libraries and the standard library

A **library** is like a toolbox. It gives you **pre-written, reusable code** (functions, classes and data structures), so you do not have to write everything from scratch.

Python comes with a large **standard library** made of built-in **modules**. They are standardized and well tested, and they cover common tasks such as:

- Interacting with the operating system
- Working with files
- Networking
- Working with date and time
- Mathematical operations
- Regular expressions
- Testing and debugging

### Popular built-in modules

| Module | What it is for |
|--------|----------------|
| `math` | More complex math, such as square roots and trigonometry |
| `random` | Generating random numbers |
| `re` | Regular expressions (short for "regular expressions") |
| `datetime` | Working with dates and times |

---

## 2. Importing a whole module

Use the `import` statement, followed by the module name. Import statements are written **at the top of the file**.

```python
import math
```

Then use **dot notation**: `module_name.function_name()`.

```python
print(math.sqrt(81))    # 9.0
```

Constants work the same way:

```python
print(math.pi)          # 3.141592653589793
```

Import statements work the same for functions, classes, constants, variables and any other element in the module.

---

## 3. Importing with an alias

Use `as` to give the module **another name**. This is used to shorten long names or to avoid naming conflicts.

```python
import math as m

print(m.sqrt(49))       # 7.0
```

Now the module is accessed as `m`, not `math`.

---

## 4. Importing specific elements

When you need only one or two things, use `from ... import ...`:

```python
from module_name import name1, name2
```

The names are then used **without the module prefix**.

```python
from math import radians, sin, cos

angle_degrees = 60
angle_radians = radians(angle_degrees)

print(angle_radians)    # 1.0471975511965976
print(sin(angle_radians))    # 0.8660254037844386
print(cos(angle_radians))    # 0.5000000000000001
```

`radians()` converts degrees to radians, and `sin()` and `cos()` expect radians. The `0.5000000000000001` is a normal floating-point rounding effect.

### Aliases for imported names

Add `as` after each name:

```python
from math import sqrt as root, pow as power

print(root(64))         # 8.0
print(power(3, 2))      # 9.0
```

### Naming conflicts

Importing names directly can cause **conflicts** if your own script already has the same name. The **later definition wins**:

```python
from math import sqrt

def sqrt(x):
    return 'mine'

print(sqrt(4))          # mine
```

My own `sqrt` replaced the one from `math`. Keep this in mind when choosing an import style.

---

## 5. Importing everything with `*`

The asterisk imports **everything the module makes public**, with no prefix needed:

```python
from math import *

print(sqrt(100))        # 10.0
print(pow(2, 5))        # 32.0
print(exp(1))           # 2.718281828459045
```

This is **generally discouraged**, because it can cause **namespace collisions** and makes it hard to see where a name comes from.

---

## 6. A class from a module

The `datetime` module has a `date` class. Create a date object and read its parts with dot notation:

```python
import datetime

launch = datetime.date(2001, 3, 25)

print(launch.day)       # 25
print(launch.month)     # 3
print(launch.year)      # 2001
print(launch)           # 2001-03-25
```

More details about each module are in the official Python documentation.

---

## 7. Common import errors (extras)

```python
import notamodule
# ModuleNotFoundError: No module named 'notamodule'

math.squareroot(4)
# AttributeError: module 'math' has no attribute 'squareroot'

from math import nothing
# ImportError: cannot import name 'nothing' from 'math'
```

---

## 8. The `if __name__ == '__main__'` idiom

`__name__` is a **special built-in variable**.

| How the file is used | Value of `__name__` |
|----------------------|---------------------|
| Run **directly** | `'__main__'` |
| **Imported** as a module | The module's name (the filename without `.py`) |

This conditional runs code **only when the script is the main program**:

```python
if __name__ == '__main__':
    # Code
```

If the script is imported, the block does **not** run. So a script can have **two purposes**: run directly for its main logic, or be imported without running that logic.

### Example with two files

`helper.py`:

```python
def greet():
    return 'hello from helper'

print('helper __name__ =', __name__)

if __name__ == '__main__':
    print('helper running directly')
    print(greet())
```

`main.py`:

```python
import helper

print('main __name__ =', __name__)
print(helper.greet())
```

Running `python helper.py`:

```
helper __name__ = __main__
helper running directly
hello from helper
```

Running `python main.py`:

```
helper __name__ = helper
main __name__ = __main__
hello from helper
```

When `helper` is imported, its `__name__` is `'helper'`, so the `if` block is skipped. Its top-level `print` still runs, because everything outside the `if` runs on import.

---

## 9. Summary table

| Syntax | What it does | How to use it |
|--------|--------------|---------------|
| `import math` | Imports the whole module | `math.sqrt(81)` |
| `import math as m` | Imports with an alias | `m.sqrt(81)` |
| `from math import sin, cos` | Imports specific names | `sin(1)` |
| `from math import sqrt as root` | Imports a name with an alias | `root(81)` |
| `from math import *` | Imports everything public (discouraged) | `sqrt(81)` |
| `if __name__ == '__main__':` | Runs code only when the file is run directly | |

---

## 10. Why this matters in cybersecurity

- **Using ready-made tools**, such as `re` to find IP addresses or patterns in logs.
- **Working with dates and times** (`datetime`) to read log timestamps.
- **Generating random values** (`random`) for tests. Real passwords and keys need the `secrets` module instead.
- **Reusing your own scripts** as modules, with `if __name__ == '__main__'` so imported tools do not run by accident.