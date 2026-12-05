"""
=== Exercise 05: Linked Lists, the Recursive Way (Bridge to Trees!) ===

A linked list is ALSO "first + rest":
    head        <- the first node
    head.next   <- the REST of the list (it's a smaller linked list!)
    None        <- an empty list (a perfect base case)

So linked lists and recursion are a natural fit.

TASK:
Write TWO functions with RECURSION (no loops!):

1. length(head)    ->  how many nodes
       length(1 -> 2 -> 3)  =  1 + length(2 -> 3)
       length(None)         =  0                     <- base case

2. find_max(head)  ->  the largest value (the list has at least 1 node)
       Think: the biggest is either head.value,
              or the biggest in the rest - whichever is bigger.
       Base case: head.next is None (only one node left)

EXAMPLES:
length(1 -> 2 -> 3)        ->  3
length(None)               ->  0
find_max(3 -> 9 -> 4)      ->  9
find_max(7)                ->  7

WHY THIS MATTERS:
In the next section (trees), every node has TWO "rests": a left one and
a right one. Loops get hard there - but recursion stays just as simple!
"""


class Node:
    """One node of a linked list. You don't need to change this."""

    def __init__(self, value, next=None):
        self.value = value
        self.next = next


def length(head):
    """Count the nodes using recursion."""
    # YOUR CODE HERE
    # NO loops!

    return None


def find_max(head):
    """Find the largest value using recursion (at least 1 node)."""
    # YOUR CODE HERE
    # NO loops and NO max()!

    return None


# ============ TEST CODE (DO NOT MODIFY) ============
def build_linked_list(values):
    """Make a linked list from a Python list. Returns the head."""
    head = None
    for value in reversed(values):
        head = Node(value, head)
    return head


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
    print("Testing length() and find_max()...")
    print("-" * 40)

    tests = [
        (length, [1, 2, 3], 3),
        (length, [], 0),
        (length, [42], 1),
        (length, list(range(50)), 50),
        (find_max, [3, 9, 4], 9),
        (find_max, [7], 7),
        (find_max, [-5, -1, -10], -1),
        (find_max, [1, 2, 3, 4, 5], 5),
        (find_max, [100, 2, 3], 100),
    ]

    all_passed = True
    for i, (func, values, expected) in enumerate(tests, 1):
        shown = values if len(values) <= 10 else "[0, 1, ..., 49]"
        try:
            result = func(build_linked_list(values))
        except Exception as e:
            result = f"ERROR: {type(e).__name__}: {e}"
        if result == expected:
            print(f"Test {i}: PASSED  {func.__name__}({shown}) -> {result}")
        else:
            print(f"Test {i}: FAILED  {func.__name__}({shown}) -> {result} (expected {expected})")
            all_passed = False

    test_num = len(tests)
    for func in (length, find_max):
        test_num += 1
        ok, message = check_recursion(func)
        if ok:
            print(f"Test {test_num}: PASSED  {func.__name__}() uses recursion")
        else:
            print(f"Test {test_num}: FAILED  {message}")
            all_passed = False

    print("-" * 40)
    if all_passed:
        print("ALL TESTS PASSED! Great job!")
    else:
        print("Some tests failed. Keep trying!")
    return all_passed


if __name__ == "__main__":
    run_tests()
