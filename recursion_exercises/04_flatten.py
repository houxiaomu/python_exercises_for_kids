"""
=== Exercise 04: Flatten a Nested List ===

TASK:
A list can have lists INSIDE it, and those can have lists inside them too!
Turn it into one flat list with no lists inside.

EXAMPLES:
[1, [2, 3], 4]               ->  [1, 2, 3, 4]
[1, [2, [3, [4]]]]           ->  [1, 2, 3, 4]
[[1, 2], [3, [4, 5]], 6]     ->  [1, 2, 3, 4, 5, 6]
[1, 2, 3]                    ->  [1, 2, 3]
[[], [[]]]                   ->  []

WHY RECURSION?
You don't know how DEEP the lists go. A loop inside a loop inside a loop...
how many loops would you write? With recursion you don't have to know!

    For each item:
        - a normal number?  ->  add it to the result
        - a LIST?           ->  flatten THAT list (call yourself!),
                                then add everything it gives back

In THIS exercise you MAY use a for loop to go through the items.
The recursion is for the lists inside the list.

HINT:
- isinstance(item, list)  ->  True if item is a list
- result.extend(other_list) adds every item of other_list to result
- The base case is hidden: a list with no lists inside never calls itself!
"""


def flatten(nested):
    """
    Flatten a nested list.

    Args:
        nested: a list that may contain lists (at any depth)
    Returns:
        A flat list of all the non-list items, in order
    """
    # YOUR CODE HERE
    result = []

    return result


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
    print("Testing flatten()...")
    print("-" * 40)

    tests = [
        ([1, [2, 3], 4], [1, 2, 3, 4]),
        ([1, [2, [3, [4]]]], [1, 2, 3, 4]),
        ([[1, 2], [3, [4, 5]], 6], [1, 2, 3, 4, 5, 6]),
        ([1, 2, 3], [1, 2, 3]),
        ([[], [[]]], []),
        ([], []),
        ([["a"], "b", [["c", "d"]]], ["a", "b", "c", "d"]),
        ([[[[[[7]]]]]], [7]),
    ]

    all_passed = True
    for i, (nested, expected) in enumerate(tests, 1):
        try:
            result = flatten(nested)
        except Exception as e:
            result = f"ERROR: {type(e).__name__}: {e}"
        if result == expected:
            print(f"Test {i}: PASSED  {nested} -> {result}")
        else:
            print(f"Test {i}: FAILED  {nested} -> {result} (expected {expected})")
            all_passed = False

    ok, message = check_recursion(flatten, allow_loops=True)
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
