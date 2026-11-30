# Equipment Tracker Workshop
# Practicing reusable functions, local scope and global scope

# Step 1: global data about the lab's equipment
available_laptops = 2
available_cables = 5
available_routers = 3


# Steps 2-4: a function that reads global variables and shows the stock
def check_lab_stock():
    total_items = available_laptops + available_cables + available_routers
    print(f'The lab has {total_items} total items:')
    print(f'- {available_laptops} laptops')
    print(f'- {available_cables} cables')
    print(f'- {available_routers} routers')


# Step 5: call the function to run its code
check_lab_stock()


# Steps 6-9: a function with parameters that returns a value.
# The parameter available_laptops shadows the global variable of the same name.
def use_laptops(available_laptops, laptops_to_use):
    if laptops_to_use > available_laptops:
        print('The lab does not have enough laptops.')
        return available_laptops
    print(f'{laptops_to_use} laptop(s) used out of {available_laptops} available.')
    return available_laptops - laptops_to_use


# Step 10: call the function with arguments
use_laptops(available_laptops, 1)

# Step 11: the global variable did not change, because the returned value was not stored
print(available_laptops)


# Steps 12-15: a function that calls another function and uses its returned value
def lend_laptop(available_laptops):
    has_enough_laptops = available_laptops >= 1
    if has_enough_laptops:
        available_laptops = use_laptops(available_laptops, 1)
        print('Lent a laptop. Done!')
    else:
        print('Could not lend a laptop. Not enough laptops!')
    return available_laptops


# Step 16: store the returned value in the global variable
available_laptops = lend_laptop(available_laptops)

# Step 17: check the stock again
check_lab_stock()