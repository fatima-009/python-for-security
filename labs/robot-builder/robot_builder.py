# Robot Builder
# Builds a robot profile: it validates the name and the three stats,
# then returns a text card with a bar for each stat.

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


# My own checks
assert create_robot(123, 4, 2, 1) == 'The robot name should be a string'
assert create_robot('', 4, 2, 1) == 'The robot should have a name'
assert create_robot('megarobotics', 4, 2, 1) == 'The robot name is too long'
assert create_robot('zed one', 4, 2, 1) == 'The robot name should not contain spaces'
assert create_robot('zed', 4.0, 2, 1) == 'All stats should be integers'
assert create_robot('zed', '4', 2, 1) == 'All stats should be integers'
assert create_robot('zed', True, 3, 3) == 'All stats should be integers'
assert create_robot('zed', 0, 4, 3) == 'All stats should be no less than 1'
assert create_robot('zed', 5, 1, 1) == 'All stats should be no more than 4'
assert create_robot('zed', 2, 2, 2) == 'The robot should start with 7 points'
assert create_robot('zed', 4, 4, 4) == 'The robot should start with 7 points'
assert create_robot('abcdefghij', 3, 2, 2).startswith('abcdefghij\n')
assert create_robot('zed', 4, 2, 1) == (
    'zed\nSPD ■■■■□□□□□□\nARM ■■□□□□□□□□\nENR ■□□□□□□□□□'
)

# Example calls
print(create_robot('zed', 4, 2, 1))
print()
print(create_robot('nova', 2, 2, 3))
print()
print(create_robot('zed one', 4, 2, 1))
print(create_robot('zed', 2, 2, 2))