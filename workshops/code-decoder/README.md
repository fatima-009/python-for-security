# Locker Code Decoder Workshop

The program reads a note, finds one digit in each line, and builds the code. In the end it decodes many notes at once.

It practices functions, strings, loops, `enumerate()`, conditionals and lists.

## What changed from the original workshop

| Original (PIN extractor) | This version (locker code decoder) |
|--------------------------|------------------------------------|
| `pin_extractor(poem)` | `code_decoder(note)` |
| `pin_extractor(poems)` | `code_decoder(notes)` |
| `secret_code` | `unlock_code` |
| `secret_codes` | `unlock_codes` |
| `poem`, `poem2`, `poem3` | `note`, `note2`, `note3` |
| A 4-line poem about stars and the moon | A 4-line note about blue birds |
| The PIN digits are in poems | The locker code digits are in notes |

> Note: the freeCodeCamp workshop checks for the original names and poems, so it would not accept this version. This version is for my own practice and for this repo.

## Topics covered in this workshop

| Topic | Used in steps |
|-------|---------------|
| Defining a function with `def` and a parameter | 1, 17 |
| The `pass` placeholder | 1 |
| Variables and empty strings | 2 |
| Multi-line strings (triple quotes) | 3 |
| Calling a function with an argument | 3, 13, 19 |
| The `split()` string method | 4, 6 |
| `for` loops | 5, 17 |
| Lists and indexing | 6, 8 |
| `enumerate()` | 7 |
| `print()` for debugging | 4 to 10 |
| `len()` | 9 |
| Converting an integer with `str()` | 10 |
| String concatenation with `+=` | 11 |
| `return` | 12, 18 |
| `if...else` to handle an edge case | 14, 15 |
| Escape characters (`\n`) | 4, 16 |
| Comments (commenting out code) | 16 |
| Nested loops | 17 |
| Appending to a list | 18 |

## How the code is hidden

The **nth digit** of the code is the **length of the nth word in the nth line**. Counting starts at 0, so line 0 uses word 0, line 1 uses word 1, and so on.

```
Blue birds              word 0 = "Blue"   -> 4
sing at dawn            word 1 = "at"     -> 2
soft and warm           word 2 = "warm"   -> 4
before the sun rises    word 3 = "rises"  -> 5
```

The locker code is **4245**.

## What I built

| Function | What it does |
|----------|--------------|
| `code_decoder(notes)` | Takes a list of notes and returns a list of locker codes, one per note |

## Files

| File | Description |
|------|-------------|
| `code_decoder.py` | The final program |
| `README.md` | Notes on the 19 steps (this file) |

## How to run

```
python code_decoder.py
```

## Output

```
['4245', '3367', '50000']
```

The first code comes from the note above. The other two codes come from `note2` and `note3`. The last note has only one word in most lines, so the missing digits become `0`.

---

## The 19 steps

### Part 1: The function and the secret code (steps 1 to 3)

**Step 1: Create the function.**
A function needs a body, so `pass` is used as a temporary placeholder. Without a body, Python raises an error.

```python
def code_decoder(note):
    pass
```

**Step 2: Create a variable for the code.**
Removed `pass` and created `unlock_code` inside the function with an empty string. The digits will be added to it later.

```python
def code_decoder(note):
    unlock_code = ''
```

**Step 3: Add a note and call the function.**
Outside the function, created a `note` variable with a **multi-line string** (triple quotes), then called the function with it. The call is useful for debugging, because errors inside the function now show in the terminal.

```python
note = '''Blue birds
sing at dawn
soft and warm
before the sun rises'''

code_decoder(note)
```

### Part 2: Splitting the note (steps 4 to 6)

**Step 4: Split the note into lines.**
The `split()` method divides a string into a list. Splitting on the newline character `\n` gives one item per line.

```python
def code_decoder(note):
    unlock_code = ''
    lines = note.split('\n')
```

**Step 5: Loop over the lines.**
Each line needs to be handled on its own. Inside the loop, `print(line)` shows what the loop sees.

```python
    for line in lines:
        print(line)
```

```
Blue birds
sing at dawn
soft and warm
before the sun rises
```

**Step 6: Split each line into words.**
Inside the loop, created `words` by splitting `line` on spaces, and printed it.

```python
    for line in lines:
        words = line.split(' ')
        print(words)
```

```
['Blue', 'birds']
['sing', 'at', 'dawn']
['soft', 'and', 'warm']
['before', 'the', 'sun', 'rises']
```

### Part 3: Finding each digit (steps 7 to 11)

**Step 7: Track the line index with `enumerate()`.**
The nth digit comes from the nth line, so the loop needs each line's index. `enumerate(lines)` gives the index and the line together, and the loop unpacks them.

```python
    for line_index, line in enumerate(lines):
        words = line.split(' ')
        print(line_index, line)
```

```
0 Blue birds
1 sing at dawn
2 soft and warm
3 before the sun rises
```

**Step 8: Pick the word at the line index.**
Changed the last `print` so it prints the word in `words` at index `line_index`.

```python
        print(words[line_index])
```

```
Blue
at
warm
rises
```

**Step 9: Get the length of the word.**
The `len()` function returns the length of a string.

```python
        print(len(words[line_index]))
```

```
4
2
4
5
```

**Step 10: Convert the length to a string.**
`len()` returns an integer, but only strings can be added to `unlock_code`. The `str()` function converts it.

```python
        print(str(len(words[line_index])))
```

**Step 11: Build the code with `+=`.**
Removed the `print` and appended each digit to `unlock_code` with the `+=` operator.

```python
        unlock_code += str(len(words[line_index]))
```

### Part 4: Returning the code (steps 12 and 13)

**Step 12: Return the code.**
Added a `return` statement on the last line of the function, **not indented** inside the loop, so it runs after all lines are done.

```python
    return unlock_code
```

**Step 13: Print the result.**
Passed the function call to `print()` to see what it returns.

```python
print(code_decoder(note))
```

```
4245
```

### Part 5: Handling a short line (steps 14 and 15)

**Step 14: Check that there are enough words.**
A line can have fewer words than expected. To test this, remove the word `warm` from the third line, so it becomes `soft and`. The program then crashes with an `IndexError: list index out of range`. To prevent this, put the `+=` line inside an `if` statement.

```python
        if len(words) > line_index:
            unlock_code += str(len(words[line_index]))
```

Without an `else`, the third digit is skipped and the code becomes `425`, which is too short.

**Step 15: Add an `else` clause.**
When there are not enough words, a `'0'` is added, so every line still gives one digit.

```python
        if len(words) > line_index:
            unlock_code += str(len(words[line_index]))
        else:
            unlock_code += '0'
```

```
4205
```

I changed the note back to `soft and warm` afterwards.

### Part 6: Decoding many notes (steps 16 to 19)

**Step 16: Add more notes.**
Created two more notes in the global scope, and commented out the `print` call for now.

```python
note2 = 'The cat sleeps\non the sofa\nnear a window\nwhile it rains outside'
note3 = 'Hello\nthere\nmy\nfriend\ntoday'

# print(code_decoder(note))
```

**Step 17: Loop over many notes.**
Changed the parameter to `notes`, and wrapped all of the function's content in a `for` loop that uses `note` as the loop variable. This makes a nested loop.

```python
def code_decoder(notes):
    for note in notes:
        unlock_code = ''
        lines = note.split('\n')
        for line_index, line in enumerate(lines):
            ...
```

**Step 18: Collect the codes in a list.**
Before the loop, created `unlock_codes` as an empty list. Replaced the old `return` line with an `append()` call, so each note's code is saved in the list.

```python
    unlock_codes = []
    for note in notes:
        ...
        unlock_codes.append(unlock_code)
```

**Step 19: Return the list and call the function.**
Returned `unlock_codes`, uncommented the call and passed all three notes in a list.

```python
    return unlock_codes


print(code_decoder([note, note2, note3]))
```

```
['4245', '3367', '50000']
```

---

## How the three codes are found

| Note | Line 0 | Line 1 | Line 2 | Line 3 | Line 4 | Code |
|------|--------|--------|--------|--------|--------|------|
| `note` | `Blue` = 4 | `at` = 2 | `warm` = 4 | `rises` = 5 | none | `4245` |
| `note2` | `The` = 3 | `the` = 3 | `window` = 6 | `outside` = 7 | none | `3367` |
| `note3` | `Hello` = 5 | no word 1: `0` | no word 2: `0` | no word 3: `0` | no word 4: `0` | `50000` |

---

## Testing different inputs

I tested the function with different values.

| Call | Result | Why |
|------|--------|-----|
| `code_decoder([])` | `[]` | No notes, so no codes |
| `code_decoder(['Hi'])` | `['2']` | One line, and word 0 has 2 letters |
| `code_decoder(['a\nb'])` | `['10']` | Line 1 has no word 1, so it gives `0` |
| `code_decoder([''])` | `['0']` | An empty note is one empty line, and an empty word has length 0 |
| A note with `soft and` as line 3 | `['4205']` | The missing word gives `0` |