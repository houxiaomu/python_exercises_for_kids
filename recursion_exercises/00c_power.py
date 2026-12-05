"""
=== Exercise 0c: Power ===

TASK:
Work out base to the power of exp (base multiplied by itself exp times),
using RECURSION. Do NOT use ** or pow(), and no loops!

EXAMPLES:
power(2, 3)    ->  8       (2 * 2 * 2)
power(5, 2)    ->  25      (5 * 5)
power(7, 1)    ->  7
power(9, 0)    ->  1       (anything to the power 0 is 1!)

THINK LIKE THIS:
    power(2, 3)  =  2 * power(2, 2)
    power(2, 2)  =  2 * power(2, 1)
    power(2, 1)  =  2 * power(2, 0)
    power(2, 0)  =  1                    <- base case

HINT:
- Which of the two numbers gets SMALLER each time?
- The base case is when exp is 0
"""


def power(base, exp):
    """
    Work out base ** exp using recursion.

    Args:
        base: a number
        exp: a whole number, 0 or more
    Returns:
        base to the power of exp
    """
    # YOUR CODE HERE
    # NO loops, NO ** and NO pow()!

    return None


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
    print("Testing power()...")
    print("-" * 40)

    tests = [
        (2, 3, 8),
        (5, 2, 25),
        (7, 1, 7),
        (9, 0, 1),
        (2, 10, 1024),
        (10, 3, 1000),
        (-2, 3, -8),
    ]

    all_passed = True
    for i, (base, exp, expected) in enumerate(tests, 1):
        try:
            result = power(base, exp)
        except Exception as e:
            result = f"ERROR: {type(e).__name__}: {e}"
        if result == expected:
            print(f"Test {i}: PASSED  power({base}, {exp}) -> {result}")
        else:
            print(f"Test {i}: FAILED  power({base}, {exp}) -> {result} (expected {expected})")
            all_passed = False

    ok, message = check_recursion(power)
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
