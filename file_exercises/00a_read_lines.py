r"""
=== Exercise 0a: Read a File ===

REAL DATA LIVES IN FILES!
So far, all your data was typed right into the code. Real data comes in
FILES. Look in the data folder next to this file - open shopping_list.txt
and see what's inside.

HOW TO READ A FILE, LINE BY LINE:
    with open(filename) as f:
        for line in f:
            print(line)

`with` opens the file and closes it again when you're done. Each `line`
is a string - and it ends with "\n" (the invisible "new line" character).
.strip() removes it, along with any spaces at the start and end.

TASK:
Return a list of the lines in the file, with the spaces and "\n" removed
from each one. Skip lines that are empty (after stripping).

EXAMPLE:
The file shopping_list.txt looks like this (with some messy spaces):
    apples
      bread

    milk
    ...

read_lines(data_file("shopping_list.txt"))
    ->  ["apples", "bread", "milk", "eggs", "cheese"]

data_file("shopping_list.txt") gives you the full path of the file in the
data folder - it's written for you below.
"""

import os

HERE = os.path.dirname(os.path.abspath(__file__))


def data_file(name):
    """The full path of a file in the data folder. You don't need to change this."""
    return os.path.join(HERE, "data", name)


def read_lines(filename):
    """
    Read the non-empty lines of a text file.

    Args:
        filename: the path of the file
    Returns:
        A list of the lines, stripped, without empty ones
    """
    # YOUR CODE HERE
    lines = []

    return lines


# ============ TEST CODE (DO NOT MODIFY) ============
import tempfile


def run_tests():
    print("Testing read_lines()...")
    print("-" * 40)

    folder = tempfile.TemporaryDirectory()
    small = os.path.join(folder.name, "small.txt")
    with open(small, "w") as f:
        f.write("one\ntwo\nthree\n")
    blank = os.path.join(folder.name, "blank.txt")
    with open(blank, "w") as f:
        f.write("\n   \n\n")
    no_end = os.path.join(folder.name, "no_end.txt")
    with open(no_end, "w") as f:
        f.write("  hello world  \nbye")

    tests = [
        ("shopping_list.txt", data_file("shopping_list.txt"),
         ["apples", "bread", "milk", "eggs", "cheese"]),
        ("3 simple lines", small, ["one", "two", "three"]),
        ("only blank lines", blank, []),
        ("spaces inside a line stay", no_end, ["hello world", "bye"]),
    ]

    all_passed = True
    for i, (label, filename, expected) in enumerate(tests, 1):
        try:
            result = read_lines(filename)
        except Exception as e:
            result = f"ERROR: {type(e).__name__}: {e}"
        if result == expected:
            print(f"Test {i}: PASSED  {label} -> {result}")
        else:
            print(f"Test {i}: FAILED  {label} -> {result} (expected {expected})")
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
