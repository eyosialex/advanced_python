"""Step 1.2: Python Tuples — Immutable Sequences and Tuple Unpacking.

Topics covered:
- Creating tuples with parentheses `(...)`
- Accessing elements by index
- Immutability (tuples cannot be modified after creation)
- Tuple unpacking into individual variables
"""

# 1. Define an RGB color as a fixed 3-value tuple
red_color = (23, 21, 56)
print("RGB tuple:", red_color)
print(f"R: {red_color[0]}")
print(f"G: {red_color[1]}")
print(f"B: {red_color[2]}")

# 2. Tuples are immutable: attempting to reassign an item raises TypeError
# red_color[0] = 34  # TypeError: 'tuple' object does not support item assignment

# 3. Unpack tuple elements directly into named variables
r, g, b = red_color
print(f"Unpacked values -> R: {r}, G: {g}, B: {b}")
