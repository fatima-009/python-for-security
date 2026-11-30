# Lab: Robot Builder

The program builds a robot profile: it validates the robot's name and its three stats, then returns a text card that shows each stat as a bar.

## What changed from the original lab

| Original lab | This version |
|--------------|--------------|
| RPG character | Robot |
| `create_character(name, strength, intelligence, charisma)` | `create_robot(robot_name, speed, armor, energy)` |
| Stats `STR`, `INT`, `CHA` | Stats `SPD`, `ARM`, `ENR` |
| `full_dot` (●) and `empty_dot` (○) | `filled` (■) and `blank` (□) |
| `The character name should be a string` | `The robot name should be a string` |
| `The character should have a name` | `The robot should have a name` |
| `The character should start with 7 points` | `The robot should start with 7 points` |

The rules are exactly the same: a name of at most 10 characters without spaces, three integer stats between 1 and 4, and a total of 7 points.

> Note: the freeCodeCamp lab tests look for the original function name, variable names and messages, so they would not pass with this version. This version is for my own practice and for this repo. The original solution is the one to submit on freeCodeCamp.

## Topics practiced

| Topic | Where it is used |
|-------|------------------|
| Defining a function with parameters | `create_robot(robot_name, speed, armor, energy)` |
| `return` for early validation | Each check returns an error message immediately |
| Type checking with `isinstance()` | Checking for `str` and `int` |
| Excluding booleans from integers | `isinstance(stat, int) and not isinstance(stat, bool)` |
| `all()` with a generator expression | Checking all three stats at once |
| String length with `len()` | `len(robot_name) > 10` |
| The `in` operator | `' ' in robot_name` |
| Comparison and boolean operators | `speed < 1 or armor < 1 or energy < 1` |
| Arithmetic | `speed + armor + energy != 7` |
| String repetition with `*` | `filled * speed + blank * (10 - speed)` |
| f-strings and `\n` | Building the four-line result |
| Constants | `filled` and `blank` defined once at the top |
| `assert` | My own checks for every rule |

## The rules

The function accepts, in order, a robot name followed by three stats: speed, armor and energy.

**The name is validated first:**

| Problem | Returned message |
|---------|------------------|
| Name is not a string | `The robot name should be a string` |
| Name is an empty string | `The robot should have a name` |
| Name is longer than 10 characters | `The robot name is too long` |
| Name contains a space | `The robot name should not contain spaces` |

**Then the stats are validated:**

| Problem | Returned message |
|---------|------------------|
| One or more stats are not integers | `All stats should be integers` |
| One or more stats are less than 1 | `All stats should be no less than 1` |
| One or more stats are more than 4 | `All stats should be no more than 4` |
| The stats do not add up to 7 | `The robot should start with 7 points` |

**If everything is valid**, the function returns a string with four lines. The first line is the robot name. Lines 2 to 4 start with the stat abbreviation (`SPD`, `ARM`, `ENR`), then a space, then filled squares equal to the stat value, then blank squares up to a total of 10.

## Files

| File | Description |
|------|-------------|
| `robot_builder.py` | The function, my own checks and example calls |
| `README.md` | Notes on how the program works (this file) |

## How to run

```
python robot_builder.py
```

## Output

```
zed
SPD ■■■■□□□□□□
ARM ■■□□□□□□□□
ENR ■□□□□□□□□□

nova
SPD ■■□□□□□□□□
ARM ■■□□□□□□□□
ENR ■■■□□□□□□□

The robot name should not contain spaces
The robot should start with 7 points
```

If one of the `assert` lines failed, Python would stop with an `AssertionError`. Since the output appears, all the checks passed.

---

## The program

```python
filled = '■'
blank = '□'


def create_robot(robot_name, speed, armor, energy):

    # Check the robot name
    if not isinstance(robot_name, str):
        return 'The robot name should be a string'

    if robot_name == '':
        return 'The robot should have a name'

    if len(robot_name) > 10:
        return 'The robot name is too long'

    if ' ' in robot_name:
        return 'The robot name should not contain spaces'

    # Check that the stats are integers (booleans are not accepted)
    if not all(isinstance(stat, int) and not isinstance(stat, bool)
               for stat in [speed, armor, energy]):
        return 'All stats should be integers'

    # Check the minimum stat value
    if speed < 1 or armor < 1 or energy < 1:
        return 'All stats should be no less than 1'

    # Check the maximum stat value
    if speed > 4 or armor > 4 or energy > 4:
        return 'All stats should be no more than 4'

    # Check the total points
    if speed + armor + energy != 7:
        return 'The robot should start with 7 points'

    # Create the stat bars
    speed_bar = filled * speed + blank * (10 - speed)
    armor_bar = filled * armor + blank * (10 - armor)
    energy_bar = filled * energy + blank * (10 - energy)

    return (
        f"{robot_name}\n"
        f"SPD {speed_bar}\n"
        f"ARM {armor_bar}\n"
        f"ENR {energy_bar}"
    )
```

## How it works

### 1. Validation order matters

The function checks the name first, then the stats, and it checks the **type before the value**. For example, comparing a string with a number (`'4' < 1`) would raise a `TypeError`, so the integer check must come before the "less than 1" and "more than 4" checks. Each `return` ends the function immediately, so only the first problem found is reported.

### 2. Checking that all stats are integers

```python
all(isinstance(stat, int) and not isinstance(stat, bool)
    for stat in [speed, armor, energy])
```

- The expression after `all(` is evaluated for each stat in the list.
- `all()` returns `True` only if **every** result is `True`.
- `isinstance(stat, int)` checks the type. In Python, `True` and `False` count as integers, so `and not isinstance(stat, bool)` rejects them explicitly.
- Putting `not` in front means the error message is returned if **any** stat fails.

### 3. Why 4.0 is rejected

`4.0` is a float, not an integer, so `isinstance(4.0, int)` is `False` and the function returns `All stats should be integers`.

### 4. Building the bars

String repetition does the work. For a speed of `4`:

```python
filled * 4 + blank * (10 - 4)     # ■■■■□□□□□□
```

Four filled squares plus six blank squares always make a bar of 10 characters.

### 5. The returned text

The result is a single string with `\n` between the lines, built with an f-string. Printing it shows four separate lines.

---

## Testing the rules

| Call | Result |
|------|--------|
| `create_robot(123, 4, 2, 1)` | `The robot name should be a string` |
| `create_robot('', 4, 2, 1)` | `The robot should have a name` |
| `create_robot('megarobotics', 4, 2, 1)` | `The robot name is too long` |
| `create_robot('zed one', 4, 2, 1)` | `The robot name should not contain spaces` |
| `create_robot('zed', 4.0, 2, 1)` | `All stats should be integers` |
| `create_robot('zed', '4', 2, 1)` | `All stats should be integers` |
| `create_robot('zed', True, 3, 3)` | `All stats should be integers` |
| `create_robot('zed', 0, 4, 3)` | `All stats should be no less than 1` |
| `create_robot('zed', 5, 1, 1)` | `All stats should be no more than 4` |
| `create_robot('zed', 2, 2, 2)` | `The robot should start with 7 points` |
| `create_robot('zed', 4, 4, 4)` | `The robot should start with 7 points` |
| `create_robot('abcdefghij', 3, 2, 2)` | A valid card (a name of exactly 10 characters is allowed) |
| `create_robot('zed', 4, 2, 1)` | The card for `zed` shown above |