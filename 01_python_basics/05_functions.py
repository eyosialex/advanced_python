"""Step 1.5: Python Functions — Positional, Keyword, *args, **kwargs & Annotations.

Topics covered:
- Default parameter values
- Positional vs. keyword arguments (and common invalid call patterns)
- Variadic positional arguments (`*args`, received as a tuple)
- Variadic keyword arguments (`**kwargs`, received as a dictionary)
- Type annotations (`__annotations__`) and return values
"""


def parrot(voltage, state="a stiff", action="voom", parrot_type="Norwegian Blue"):
    """Print parrot dialogue demonstrating default and keyword arguments."""
    print("-- This parrot wouldn't", action, end=" ")
    print("if you put", voltage, "volts through it.")
    print("-- Lovely plumage, the", parrot_type)
    print("-- It's", state, "!")


print("=== 1. Default, Positional & Keyword Arguments ===")
parrot(1000)                                           # 1 positional argument
parrot(voltage=1000)                                   # 1 keyword argument
parrot(voltage=1000000, action="VOOOOOM")              # 2 keyword arguments
parrot(action="VOOOOOM", voltage=1000000)              # keyword order does not matter
parrot("a million", "bereft of life", "jump")          # 3 positional arguments
parrot("a thousand", state="pushing up the daisies")   # positional + keyword

# Common invalid calls (kept commented so the module executes cleanly):
# parrot()                      # TypeError: missing required positional argument 'voltage'
# parrot(voltage=5.0, "dead")   # SyntaxError: positional argument follows keyword argument
# parrot(110, voltage=220)      # TypeError: multiple values for argument 'voltage'
# parrot(actor="John Cleese")   # TypeError: unexpected keyword argument 'actor'


def cheeseshop(kind, *arguments, **keywords):
    """Demonstrate `*args` (tuple) and `**kwargs` (dict) parameter packing."""
    print("\n=== 2. *args and **kwargs ===")
    print("-- Do you have any", kind, "?")
    print("-- I'm sorry, we're all out of", kind)
    for arg in arguments:
        print(" ", arg)
    print("-" * 40)
    for key, value in keywords.items():
        print(f"  {key} : {value}")


cheeseshop(
    "Limburger",
    "It's very runny, sir.",
    "It's really very, VERY runny, sir.",
    shopkeeper="Michael Palin",
    client="John Cleese",
    sketch="Cheese Shop Sketch",
)


def make_breakfast(ham: str, eggs: str = "eggs") -> str:
    """Demonstrate Python function type annotations and return values."""
    print("\n=== 3. Function Annotations ===")
    print("Annotations:", make_breakfast.__annotations__)
    print("Arguments:", ham, eggs)
    return f"{ham} and {eggs}"


result = make_breakfast("spam")
print("Returned value:", result)
