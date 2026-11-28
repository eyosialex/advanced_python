"""Step 1.1: Python Lists — Creation, Indexing, Slicing, and Mutability.

Topics covered:
- Creating lists and accessing elements with positive/negative indexing
- Concatenating lists with `+`
- Modifying elements in place (lists are mutable, unlike strings/tuples)
- Appending items, replacing/removing slices, clearing, and checking `len()`
"""

# 1. Create a list of square numbers
squares = [1, 4, 9, 16, 25]
print("Squares:", squares)
print("First element (index 0):", squares[0])    # 1
print("Last element (index -1):", squares[-1])   # 25

# 2. Concatenation creates a new combined list
more_squares = squares + [36, 49, 64, 81, 100]
print("Concatenated:", more_squares)

# 3. Mutability: update an incorrect item in place
cubes = [1, 8, 27, 65, 125]  # 4 ** 3 should be 64, not 65
cubes[3] = 64                # Replace index 3 in place
print("Fixed cubes:", cubes)

# 4. Add new items to the end using append()
cubes.append(216)            # 6 ** 3
cubes.append(7 ** 3)         # 343
print("Appended cubes:", cubes)

# 5. Slicing: replace, delete, or clear portions of a list
letters = ["a", "b", "c", "d", "e", "f", "g"]
print("\nOriginal letters:", letters)

# Replace indices 2, 3, 4 ('c', 'd', 'e') with uppercase equivalents
letters[2:5] = ["C", "D", "E"]
print("After slice replacement:", letters)

# Remove indices 2, 3, 4 by assigning an empty list
letters[2:5] = []
print("After slice removal:", letters)

# Clear the entire list via full-slice assignment
letters[:] = []
print("After clearing list:", letters)

# 6. Check list length with len()
letters = ["a", "b", "c", "d"]
print("Length of", letters, "is:", len(letters))
