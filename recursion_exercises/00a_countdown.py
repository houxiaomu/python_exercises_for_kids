"""
=== Exercise 0a: Countdown (Your First Recursion!) ===

WHAT IS RECURSION?
Recursion is when a function CALLS ITSELF to solve a smaller piece of the problem.

Think of Russian nesting dolls. To find the smallest doll:
    - open the doll
    - is there a doll inside? Do the SAME thing with that smaller doll
    - no doll inside? You found it - STOP!

Every recursive function needs TWO parts:
    1. BASE CASE    - the tiny problem you can answer right away (STOP here!)
    2. RECURSIVE    - solve a SMALLER problem by calling yourself,
       CASE           then use that answer

Without a base case, the function calls itself forever and crashes!

TASK:
Return a countdown list from n down to 1, using RECURSION (no loops!).

EXAMPLES:
countdown(3)   ->  [3, 2, 1]
countdown(1)   ->  [1]
countdown(0)   ->  []

THINK LIKE THIS:
    countdown(3)  =  [3] + countdown(2)
    countdown(2)  =  [2] + countdown(1)
    countdown(1)  =  [1] + countdown(0)
    countdown(0)  =  []                     <- base case!

    Now come back up:
    countdown(1) = [1] + []        = [1]
    countdown(2) = [2] + [1]       = [2, 1]
    countdown(3) = [3] + [2, 1]    = [3, 2, 1]

HINT:
    if n == 0:
        return ...            # base case
    return [n] + countdown(...)
"""


def countdown(n):
    """
    Count down from n to 1 using recursion.

    Args:
        n: a whole number, 0 or more
    Returns:
        A list [n, n-1, ..., 1]
    """
    # YOUR CODE HERE
    # NO loops! Call countdown() inside countdown().

    return []


# ============ TEST CODE (DO NOT MODIFY) ============
def check_recursion(func, allow_loops=False):
    """Check that func calls itself, and (unless allowed) uses no loops."""
    import ast
    import inspect
    import textwrap
    try:
        tree = ast.parse(textwrap.dedent(inspect.getsource(func)))
    except (OSError, TypeError):
        return True, ""
    fn = tree.body[0]
    loops = (ast.For, ast.While, ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp)
    calls_itself = any(isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == fn.name
                       for n in ast.walk(fn))
    has_loop = any(isinstance(n, loops) for n in ast.walk(fn))
    if not calls_itself:
        return False, f"{fn.name}() never calls {fn.name}() - that's not recursion yet!"
    if has_loop and not allow_loops:
        return False, f"{fn.name}() uses a loop - try to solve it with recursion only!"
    return True, ""


def run_tests():
    print("Testing countdown()...")
    print("-" * 40)

    tests = [
        (3, [3, 2, 1]),
        (1, [1]),
        (0, []),
        (5, [5, 4, 3, 2, 1]),
        (10, [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]),
    ]

    all_passed = True
    for i, (n, expected) in enumerate(tests, 1):
        try:
            result = countdown(n)
        except Exception as e:
            result = f"ERROR: {type(e).__name__}: {e}"
        if result == expected:
            print(f"Test {i}: PASSED  countdown({n}) -> {result}")
        else:
            print(f"Test {i}: FAILED  countdown({n}) -> {result} (expected {expected})")
            all_passed = False

    ok, message = check_recursion(countdown)
    if ok:
        print(f"Test {len(tests) + 1}: PASSED  uses recursion")
    else:
        print(f"Test {len(tests) + 1}: FAILED  {message}")
        all_passed = False

    print("-" * 40)
    if all_passed:
        print("ALL TESTS PASSED! Great job!")
    else:
        print("Some tests failed. Keep trying!")
    return all_passed


if __name__ == "__main__":
    run_tests()
