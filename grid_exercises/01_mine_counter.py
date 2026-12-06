"""
=== Exercise 01: Mine Counter ===

TASK:
A field has hidden mines. "*" is a mine, "." is a safe square.
Make the HINT MAP: every safe square becomes a digit telling how many
mines touch it - including the 4 DIAGONAL squares (up to 8 neighbors!).
Mines stay "*". Return the new grid as a list of strings.

EXAMPLE:
    field = ["*...",            hints = ["*211",
             "..*.",                     "12*1",
             "...."]                     "0111"]

    Look at row 1, column 1 (the "2"):
        * . .
        . ? *        it touches 2 mines -> "2"
        . . .

MORE EXAMPLES:
["."]     ->  ["0"]
["*"]     ->  ["*"]
["*.*"]   ->  ["*2*"]

HINT:
- Build each new row as a string, one square at a time
  (or as a list of characters, then "".join(...) it)
- For a safe square, look at all 8 neighbors:
      for d_row in [-1, 0, 1]:
          for d_col in [-1, 0, 1]:
              ...skip (0, 0) - that's the square itself!
  Count the ones that are inside the grid AND are "*".
- str(3) turns the number 3 into the text "3".
"""


def in_bounds(grid, row, col):
    """Check if (row, col) is inside the grid. You don't need to change this."""
    return 0 <= row < len(grid) and 0 <= col < len(grid[0])


def mine_counter(field):
    """
    Build the hint map for a mine field.

    Args:
        field: a list of strings made of "*" and "."
    Returns:
        A new list of strings: mines stay "*", safe squares become digits
    """
    # YOUR CODE HERE
    hints = []

    return hints


# ============ TEST CODE (DO NOT MODIFY) ============
def run_tests():
    print("Testing mine_counter()...")
    print("-" * 40)

    tests = [
        (["*...",
          "..*.",
          "...."],
         ["*211",
          "12*1",
          "0111"]),
        (["."], ["0"]),
        (["*"], ["*"]),
        (["*.*"], ["*2*"]),
        (["***",
          "*.*",
          "***"],
         ["***",
          "*8*",
          "***"]),
        ([".",
          "*",
          "."],
         ["1",
          "*",
          "1"]),
        (["....",
          ".*..",
          "...*"],
         ["1110",
          "1*21",
          "112*"]),
    ]

    all_passed = True
    for i, (field, expected) in enumerate(tests, 1):
        try:
            result = mine_counter(field)
        except Exception as e:
            result = f"ERROR: {type(e).__name__}: {e}"
        if result == expected:
            print(f"Test {i}: PASSED  {field} -> {result}")
        else:
            print(f"Test {i}: FAILED  {field}")
            print(f"         got      {result}")
            print(f"         expected {expected}")
            all_passed = False

    print("-" * 40)
    if all_passed:
        print("ALL TESTS PASSED! Great job!")
    else:
        print("Some tests failed. Keep trying!")
    return all_passed


if __name__ == "__main__":
    run_tests()
