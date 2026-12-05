"""
=== Exercise 0b: Sum from 1 to n ===

TASK:
Add up all the whole numbers from 1 to n, using RECURSION (no loops!).

EXAMPLES:
sum_to(3)    ->  6        (1 + 2 + 3)
sum_to(5)    ->  15       (1 + 2 + 3 + 4 + 5)
sum_to(1)    ->  1
sum_to(0)    ->  0

THINK LIKE THIS:
    sum_to(5)  =  5 + sum_to(4)
    sum_to(4)  =  4 + sum_to(3)
    ...
    sum_to(0)  =  0              <- base case

HINT:
- What is the base case? (When can you answer without any work?)
- What is the recursive case? (Use a SMALLER n)
- Compare with math_exercises/01_factorial.py -
  factorial multiplies, this one adds!
"""


def sum_to(n):
    """
    Add up 1 + 2 + ... + n using recursion.

    Args:
        n: a whole number, 0 or more
    Returns:
        The sum
    """
    # YOUR CODE HERE
    # NO loops! Call sum_to() inside sum_to().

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
    print("Testing sum_to()...")
    print("-" * 40)

    tests = [
        (3, 6),
        (5, 15),
        (1, 1),
        (0, 0),
        (10, 55),
        (100, 5050),
    ]

    all_passed = True
    for i, (n, expected) in enumerate(tests, 1):
        try:
            result = sum_to(n)
        except Exception as e:
            result = f"ERROR: {type(e).__name__}: {e}"
        if result == expected:
            print(f"Test {i}: PASSED  sum_to({n}) -> {result}")
        else:
            print(f"Test {i}: FAILED  sum_to({n}) -> {result} (expected {expected})")
            all_passed = False

    ok, message = check_recursion(sum_to)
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
