r"""
=== Exercise 0b: Write a File ===

TASK:
Write every string in `lines` into a file, ONE PER LINE.
Each line must end with "\n" - including the last one.

EXAMPLE:
write_lines("todo.txt", ["feed the cat", "do homework"])
    makes a file todo.txt that contains:
    feed the cat
    do homework

    (the exact text is  "feed the cat\ndo homework\n")

HOW TO WRITE A FILE:
    with open(filename, "w") as f:
        f.write("hello\n")

The "w" means WRITE. Careful: "w" wipes out what was in the file before!
If the file doesn't exist yet, Python makes it.

Unlike print(), f.write() does NOT add a "\n" for you - add it yourself.

This function doesn't return anything - its job is to make the file.
"""


def write_lines(filename, lines):
    """
    Write each string on its own line in a file.

    Args:
        filename: the path of the file to write
        lines: a list of strings
    """
    # YOUR CODE HERE
    pass


# ============ TEST CODE (DO NOT MODIFY) ============
import os
import tempfile


def run_tests():
    print("Testing write_lines()...")
    print("-" * 40)

    folder = tempfile.TemporaryDirectory()

    def written(name, steps):
        path = os.path.join(folder.name, name)
        for lines in steps:
            write_lines(path, lines)
        if not os.path.exists(path):
            return "(no file was made)"
        with open(path) as f:
            return f.read()

    tests = [
        ("two lines", "todo.txt", [["feed the cat", "do homework"]],
         "feed the cat\ndo homework\n"),
        ("one line", "one.txt", [["hello"]], "hello\n"),
        ("empty list makes an empty file", "empty.txt", [[]], ""),
        ("numbers as text", "scores.txt", [["Amy 88", "Ben 72", "Cal 95"]],
         "Amy 88\nBen 72\nCal 95\n"),
        ("writing again replaces the old file", "again.txt", [["old", "stuff"], ["new"]],
         "new\n"),
    ]

    all_passed = True
    for i, (label, name, steps, expected) in enumerate(tests, 1):
        try:
            result = written(name, steps)
        except Exception as e:
            result = f"ERROR: {type(e).__name__}: {e}"
        if result == expected:
            print(f"Test {i}: PASSED  {label} -> {result!r}")
        else:
            print(f"Test {i}: FAILED  {label} -> {result!r} (expected {expected!r})")
            all_passed = False

    folder.cleanup()
    print("-" * 40)
    if all_passed:
        print("ALL TESTS PASSED! Great job!")
    else:
        print("Some tests failed. Keep trying!")
    return all_passed


if __name__ == "__main__":
    run_tests()
