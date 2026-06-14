# Raising Exceptions

import sys
import math

# # 1. Base Exception
try:
    raise Exception("Smart oven heating element failure")
except Exception as e:
    print(e)

# # 2. StopIteration
def dispense_coffee_beans():
    yield "Espresso Blend Shot"

grinder = dispense_coffee_beans()
try:
    next(grinder)
    next(grinder)  # nothing left to yield
except StopIteration:
    print("Bean hopper is empty")

# # 3. SystemExit
try:
    sys.exit("Shutting down refrigerator for defrost cycle")
except SystemExit as e:
    print(e)

# # 4. StandardError (doesn't exist in Python 3, use Exception instead)
try:
    raise Exception("Legacy Microwave firmware error - upgraded to Python 3")
except Exception as e:
    print(e)

# # 5. ArithmeticError
try:
    raise ArithmeticError("Ingredient scaler algorithm failure")
except ArithmeticError as e:
    print(e)

# # 6. OverflowError
try:
    print(math.exp(1000))  # too large to represent
except OverflowError as e:
    print(e)

# # 7. FloatingPointError
# Needs fpectl module (rarely available). Simulated example:
try:
    raise FloatingPointError("Induction cooktop temperature balance failed")
except FloatingPointError as e:
    print(e)

# # 8. ZeroDivisionError
try:
    portions = 5 / 0
except ZeroDivisionError as e:
    print(e)

# # 9. AssertionError
try:
    assert 100 == 200, "Water temperature is not at boiling point"
except AssertionError as e:
    print(e)

# # 10. AttributeError
try:
    recipe = "Pancake Mix"
    recipe.bake(350)  # string has no bake method
except AttributeError as e:
    print(e)

# # 11. EOFError
# Simulated - input() raises this when it hits end of file
try:
    raise EOFError("Barcode scanner lost connection at end of label")
except EOFError as e:
    print(e)

# # 12. ImportError
try:
    import smart_airfryer_plugin
except ImportError as e:
    print(e)

# # 13. KeyboardInterrupt
try:
    raise KeyboardInterrupt
except KeyboardInterrupt:
    print("Emergency Stop button was pressed")