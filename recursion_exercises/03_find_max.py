"""
=== Exercise 03: Find the Max with Recursion ===

TASK:
Find the LARGEST number in a list using RECURSION (no loops, no max()).
The list always has at least 1 number.

EXAMPLES:
[3, 1, 4, 1, 5]   ->  5
[10, 2]           ->  10
[7]               ->  7
[-5, -1, -10]     ->  -1

find_max - the RECURSIVE way!
You've found the max with a for loop, in a dictionary, in a table,
and in a linked list. Now think about it a NEW way:

    "The biggest number in the list is EITHER the first number,
     OR the biggest number in the rest of the list - whichever is bigger."

    find_max([3, 1, 4])
        first = 3
        rest_max = find_max([1, 4])
                       first = 1
                       rest_max = find_max([4])  ->  4   <- base case: only one number!
                       bigger of 1 and 4  ->  4
        bigger of 3 and 4  ->  4

HINT:
- Base case: the list has only ONE number. What's the max?
- Recursive case:
      rest_max = find_max(numbers[1:])
      then return whichever is bigger: numbers[0] or rest_max
"""


def find_max(numbers):
    """
    Find the largest number using recursion.

    Args:
        numbers: a list of at least 1 number
    Returns:
        The largest number
    """
    # YOUR CODE HERE
    # NO loops and NO max()!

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
    print("Testing find_max()...")
    print("-" * 40)

    tests = [
        ([3, 1, 4, 1, 5], 5),
        ([10, 2], 10),
        ([7], 7),
        ([-5, -1, -10], -1),
        ([1, 2, 3, 4, 5], 5),
        ([5, 4, 3, 2, 1], 5),
        ([2, 9, 2], 9),
    ]

    all_passed = True
    for i, (numbers, expected) in enumerate(tests, 1):
        try:
            result = find_max(list(numbers))
        except Exception as e:
            result = f"ERROR: {type(e).__name__}: {e}"
        if result == expected:
            print(f"Test {i}: PASSED  {numbers} -> {result}")
        else:
            print(f"Test {i}: FAILED  {numbers} -> {result} (expected {expected})")
            all_passed = False

    ok, message = check_recursion(find_max)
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
