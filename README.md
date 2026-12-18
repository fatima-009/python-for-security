# Python for Security

This repo contains my study notes, workshop solutions, labs and (later) mini projects.

I write the notes in my own words, with my own examples, and I run the code to check the outputs.

## Repository structure

```
python-for-security/
├── README.md
├── 01-basics/                      # variables, strings, numbers, conditionals
│   ├── intro.md
│   ├── variables.md
│   ├── data_types.md
│   ├── declaring_variables.md
│   ├── comments.md
│   ├── strings.md
│   ├── string_concatenation.md
│   ├── string_interpolation.md
│   ├── string_slicing.md
│   ├── string_methods.md
│   ├── integers_and_floats.md
│   ├── augmented_assignments.md
│   ├── fstring_number_formatting.md
│   ├── conditional_statements.md
│   ├── truthy_falsy_and_boolean_operators.md
│   └── identity_operators.md
├── 02-functions-and-scope/
│   ├── functions.md
│   └── scope.md
├── 03-sequences-and-loops/
│   ├── lists.md
│   ├── list_methods.md
│   ├── tuples.md
│   ├── tuple_methods.md
│   ├── loops.md
│   ├── ranges.md
│   ├── enumerate_and_zip.md
│   └── list_comprehensions.md
├── 04-dictionaries-and-sets/
│   ├── dictionaries.md
│   ├── looping_over_dictionaries.md
│   └── sets.md
├── 05-modules/
│   └── standard_library_and_modules.md
├── 06-regular-expressions/
│   ├── regular_expressions_basics.md
│   ├── regex_special_sequences_and_quantifiers.md
│   └── re_module_functions.md
├── workshops/                      # hands-on workshops (code + write-up)
│   ├── report-card/
│   ├── employee-card/
│   ├── employee-profile-validator/
│   ├── bill-splitter/
│   ├── movie-ticket-calculator/
│   ├── lab-equipment-tracker/
│   └── locker-code-decoder/
└── labs/                           # lab solutions (code + write-up)
    ├── apply-discount/
    ├── delivery-route-planner/
    └── robot-builder/
```

## Study notes

### 01 - Basics: getting started

| Notes | What it covers |
|-------|----------------|
| [Introduction to Python](01-basics/intro.md) | What Python is, what it is used for, tools to set up, and related skills |
| [Variables](01-basics/variables.md) | Variables, naming conventions and `print()` |
| [Declaring variables](01-basics/declaring_variables.md) | Assignment, dynamic typing, multiple assignment, constants and type hints |
| [Data types](01-basics/data_types.md) | Common data types, `type()` and `isinstance()` |
| [Comments](01-basics/comments.md) | `#` comments, docstrings and good commenting habits |

### 01 - Basics: strings

| Notes | What it covers |
|-------|----------------|
| [Strings and immutability](01-basics/strings.md) | Quotes, multiline strings, escape sequences, `in`, `len()`, indexing and immutability |
| [String concatenation](01-basics/string_concatenation.md) | `+`, `*`, `str()`, `+=` and `*=` |
| [String interpolation](01-basics/string_interpolation.md) | f-strings and expressions inside `{}` |
| [String slicing](01-basics/string_slicing.md) | `[start:stop:step]`, negative indexes and reversing |
| [String methods](01-basics/string_methods.md) | `upper()`, `lower()`, `strip()`, `replace()`, `split()`, `join()`, `find()` and more |

### 01 - Basics: numbers and math

| Notes | What it covers |
|-------|----------------|
| [Integers and floats](01-basics/integers_and_floats.md) | Arithmetic operators, rounding errors, `int()`, `float()`, `round()`, `abs()` and `pow()` |
| [Augmented assignments](01-basics/augmented_assignments.md) | `+=`, `-=`, `*=`, `/=`, `//=`, `%=`, `**=` and bitwise forms |
| [Formatting numbers in f-strings](01-basics/fstring_number_formatting.md) | `.2f`, rounding for display and `round()` vs formatting |

### 01 - Basics: booleans and conditionals

| Notes | What it covers |
|-------|----------------|
| [Conditional statements](01-basics/conditional_statements.md) | Comparison operators, `if`, `else`, `elif` and indentation |
| [Truthy/falsy values and boolean operators](01-basics/truthy_falsy_and_boolean_operators.md) | `bool()`, `and`, `or`, `not` and short-circuiting |
| [Identity operators](01-basics/identity_operators.md) | `is`, `is not` and how they differ from `==` |

### 02 - Sequences and loops

| Notes | What it covers |
|-------|----------------|
| [Lists](03-sequences-and-loops/lists.md) | Creating lists, indexing, slicing, nested lists, unpacking, `del` and `in` |
| [List methods](03-sequences-and-loops/list_methods.md) | `append()`, `extend()`, `insert()`, `remove()`, `pop()`, `sort()`, `sorted()`, `reverse()` and `index()` |
| [Tuples](03-sequences-and-loops/tuples.md) | Immutability, unpacking, swapping, returning tuples and comparing tuples |
| [Tuple methods](03-sequences-and-loops/tuple_methods.md) | `count()`, `index()` and `sorted()` with `key` and `reverse` |
| [Loops](03-sequences-and-loops/loops.md) | `for`, `while`, nested loops, `break`, `continue` and loop `else` |
| [Ranges](03-sequences-and-loops/ranges.md) | `range(start, stop, step)`, negative steps and `list(range())` |
| [`enumerate()` and `zip()`](03-sequences-and-loops/enumerate_and_zip.md) | Tracking an index and looping over several iterables at once |
| [List comprehensions](03-sequences-and-loops/list_comprehensions.md) | Comprehensions, `filter()`, `map()` and `sum()` |


### 03 - Functions and scope

| Notes | What it covers |
|-------|----------------|
| [Functions](02-functions-and-scope/functions.md) | Defining and calling functions, parameters, arguments and `return` |
| [Scope](02-functions-and-scope/scope.md) | Local and global variables, and name shadowing |

### 04 - Dictionaries and sets

| Notes | What it covers |
|-------|----------------|
| [Dictionaries](04-dictionaries-and-sets/dictionaries.md) | Key-value pairs, `get()`, `keys()`, `values()`, `items()`, `pop()`, `update()` and more |
| [Looping over dictionaries](04-dictionaries-and-sets/looping_over_dictionaries.md) | Looping over keys, values and items, changing values and `enumerate()` |
| [Sets](04-dictionaries-and-sets/sets.md) | Unique values, `add()`, `remove()`, `discard()`, set operators and comparing sets |

### 05 - Modules

| Notes | What it covers |
|-------|----------------|
| [Standard library and modules](05-modules/standard_library_and_modules.md) | `import`, aliases, `from ... import`, `*` imports and `if __name__ == '__main__'` |

### 06 - Regular expressions

| Notes | What it covers |
|-------|----------------|
| [Regular expressions basics](06-regular-expressions/regular_expressions_basics.md) | The `re` module, `re.search()`, match objects and flags |
| [Special sequences and quantifiers](06-regular-expressions/regex_special_sequences_and_quantifiers.md) | `\d`, `\w`, `\s`, raw strings, `+`, `*`, `?`, `{n}` and `{n,m}` |
| [Functions in the `re` module](06-regular-expressions/re_module_functions.md) | `match()`, `fullmatch()`, `findall()` and `sub()` |

## Workshops

Each workshop has its own folder with the final code and a README that explains every step.

| Workshop | Topics practiced |
|----------|------------------|
| [Report Card](workshops/report-card/) | Data types (`str`, `bool`, `int`, `float`), `type()`, `isinstance()` |
| [Employee Card](workshops/employee-card/) | String concatenation, `+=`, `str()`, f-strings and slicing |
| [Employee Profile Validator](workshops/employee-profile-validator/) | String methods, method chaining, `.find()`, `.split()`, `.join()` and `.count()` |
| [Bill Splitter](workshops/bill-splitter/) | Numbers, `+=`, percentages, division and `round()` |
| [Movie Ticket Calculator](workshops/movie-ticket-calculator/) | Booleans, `if` / `else`, truthiness, `and`, `or` and `not` |
| [Lab Equipment Tracker](workshops/lab-equipment-tracker/) | Functions, parameters, `return`, local and global scope |
| [Locker Code Decoder](workshops/locker-code-decoder/) | `split()`, loops, `enumerate()`, `if` / `else`, lists and functions |

## Labs

| Lab | Topics practiced |
|-----|------------------|
| [Apply Discount](labs/apply-discount/) | Functions, conditions, validation and `return` |
| [Delivery Route Planner](labs/delivery-route-planner/) | Booleans, truthy and falsy values and conditional logic |
| [Robot Builder](labs/robot-builder/) | Functions, validation, strings and building a text card |

## Progress

- [x] Introduction to Python
- [x] Variables and data types
- [x] Strings
- [x] Numbers and mathematical operations
- [x] Booleans and conditionals
- [x] Functions and scope
- [x] Sequences and loops
  - [x] Lists and list methods
  - [x] Tuples and tuple methods
  - [x] Loops and ranges
  - [x] `enumerate()`, `zip()` and list comprehensions
  - [x] Lambda functions
- [x] Dictionaries and sets
- [x] Modules and the standard library
- [x] Regular expressions
- [ ] File handling

## Tools

- Python 3
- VS Code
- Git and GitHub

## Related repositories

- `overthewire-writeups`: my OverTheWire (Bandit and Natas) write-ups. (repo: `https://github.com/fatima-009/overthewire-writeups`.)

## Disclaimer

All security-related code here is for educational purposes
and tested only on systems I own or in authorized labs.