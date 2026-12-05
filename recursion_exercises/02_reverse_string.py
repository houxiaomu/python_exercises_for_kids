"""
=== Exercise 02: Reverse a String with Recursion ===

TASK:
Reverse a string using RECURSION (no loops, no [::-1], no reversed()).

EXAMPLES:
"abc"       ->  "cba"
"hello"     ->  "olleh"
"a"         ->  "a"
""          ->  ""

THE BIG IDEA:
Take the FIRST letter off, reverse the REST, and stick the first letter
on the END:

    reverse("abc")  =  reverse("bc") + "a"
    reverse("bc")   =  reverse("c")  + "b"
    reverse("c")    =  reverse("")   + "c"
    reverse("")     =  ""                       <- base case

    Coming back up:  ""  ->  "c"  ->  "cb"  ->  "cba"

HINT:
- text[0]  is the first letter
- text[1:] is the rest
- Base case: an empty string
"""


def reverse_string(text):
    """
    Reverse a string using recursion.

    Args:
        text: a string
    Returns:
        The string backwards
    """
    # YOUR CODE HERE
    # NO loops, NO [::-1], NO reversed()!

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
    print("Testing reverse_string()...")
    print("-" * 40)

    tests = [
        ("abc", "cba"),
        ("hello", "olleh"),
        ("a", "a"),
        ("", ""),
        ("racecar", "racecar"),
        ("Python!", "!nohtyP"),
    ]

    all_passed = True
    for i, (text, expected) in enumerate(tests, 1):
        try:
            result = reverse_string(text)
        except Exception as e:
            result = f"ERROR: {type(e).__name__}: {e}"
        if result == expected:
            print(f"Test {i}: PASSED  {text!r} -> {result!r}")
        else:
            print(f"Test {i}: FAILED  {text!r} -> {result!r} (expected {expected!r})")
            all_passed = False

    ok, message = check_recursion(reverse_string)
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
