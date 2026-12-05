"""
=== Exercise 01: Sum a List with Recursion ===

TASK:
Add up all the numbers in a list, using RECURSION (no loops, no sum()).

EXAMPLES:
[1, 2, 3, 4]    ->  10
[5]             ->  5
[]              ->  0

THE BIG IDEA:
A list is "the FIRST item" + "the REST of the list".
    numbers     = [1, 2, 3, 4]
    numbers[0]  = 1              <- the first item
    numbers[1:] = [2, 3, 4]      <- the rest (a SMALLER list!)

So:
    sum_list([1, 2, 3, 4])  =  1 + sum_list([2, 3, 4])
    sum_list([2, 3, 4])     =  2 + sum_list([3, 4])
    sum_list([3, 4])        =  3 + sum_list([4])
    sum_list([4])           =  4 + sum_list([])
    sum_list([])            =  0                       <- base case

HINT:
- Base case: the list is empty
- Recursive case: first item + sum_list(the rest)
"""


def sum_list(numbers):
    """
    Add up a list using recursion.

    Args:
        numbers: a list of numbers (can be empty)
    Returns:
        The total
    """
    # YOUR CODE HERE
    # NO loops and NO sum()!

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
    print("Testing sum_list()...")
    print("-" * 40)

    tests = [
        ([1, 2, 3, 4], 10),
        ([5], 5),
        ([], 0),
        ([10, -3, 7], 14),
        ([1, 1, 1, 1, 1, 1], 6),
    ]

    all_passed = True
    for i, (numbers, expected) in enumerate(tests, 1):
        try:
            result = sum_list(list(numbers))
        except Exception as e:
            result = f"ERROR: {type(e).__name__}: {e}"
        if result == expected:
            print(f"Test {i}: PASSED  {numbers} -> {result}")
        else:
            print(f"Test {i}: FAILED  {numbers} -> {result} (expected {expected})")
            all_passed = False

    ok, message = check_recursion(sum_list)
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
