"""Step 1.6: Python Variable Scope — Local, Enclosing (`nonlocal`), and Global.

Topics covered:
- LEGB rule (Local -> Enclosing -> Global -> Built-in)
- How `do_local()` only modifies its own local variable
- How `nonlocal` modifies the enclosing function's variable
- How `global` creates/modifies a module-level variable
"""


def scope_test():
    """Demonstrate local, nonlocal, and global variable bindings."""

    def do_local():
        # Creates a brand-new local variable; does NOT affect `spam` in scope_test()
        spam = "local spam"

    def do_nonlocal():
        # Rebinds `spam` in the enclosing scope_test() function
        nonlocal spam
        spam = "nonlocal spam"

    def do_global():
        # Rebinds `spam` at the module (global) level, leaving enclosing `spam` untouched
        global spam
        spam = "global spam"

    spam = "test spam"

    do_local()
    print("After local assignment:", spam)      # Still "test spam"

    do_nonlocal()
    print("After nonlocal assignment:", spam)   # Now "nonlocal spam"

    do_global()
    print("After global assignment:", spam)     # Enclosing scope is still "nonlocal spam"


scope_test()
print("In global scope:", spam)                 # Global variable is "global spam"
