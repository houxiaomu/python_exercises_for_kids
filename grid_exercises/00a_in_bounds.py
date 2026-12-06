"""
=== Exercise 0a: Is It Inside the Grid? ===

WELCOME TO GRIDS!
A grid is a list of strings, one string per row - like a map:

    grid = ["S.#.",       row 0
            ".##.",       row 1
            "...E"]       row 2
             0123  <- column numbers

    grid[2][3]  ->  "E"       (row 2, column 3)
    len(grid)     ->  3       (how many rows)
    len(grid[0])  ->  4       (how many columns)

TASK:
Return True if (row, col) is INSIDE the grid, otherwise False.

EXAMPLES (the grid above):
in_bounds(grid, 0, 0)   ->  True
in_bounds(grid, 2, 3)   ->  True      (the bottom-right corner)
in_bounds(grid, 3, 0)   ->  False     (there is no row 3)
in_bounds(grid, 0, 4)   ->  False     (there is no column 4)
in_bounds(grid, -1, 0)  ->  False

WATCH OUT FOR -1!
grid[-1] does NOT crash in Python - it quietly gives you the LAST row.
That's why you can't just "try it and see" - you must check the numbers.

HINT:
A row is inside if it is at least 0 AND smaller than the number of rows.
Same idea for the column.
"""


def in_bounds(grid, row, col):
    """
    Check if a position is inside the grid.

    Args:
        grid: a list of strings (all the same length)
        row: the row number
        col: the column number
    Returns:
        True if (row, col) is inside the grid, otherwise False
    """
    # YOUR CODE HERE

    return None


# ============ TEST CODE (DO NOT MODIFY) ============
def run_tests():
    print("Testing in_bounds()...")
    print("-" * 40)

    grid = ["S.#.",
            ".##.",
            "...E"]
    tests = [
        (grid, 0, 0, True),
        (grid, 2, 3, True),
        (grid, 1, 2, True),
        (grid, 3, 0, False),
        (grid, 0, 4, False),
        (grid, -1, 0, False),
        (grid, 0, -1, False),
        (grid, 3, 4, False),
        (["#"], 0, 0, True),
        (["#"], 1, 1, False),
    ]

    all_passed = True
    for i, (g, row, col, expected) in enumerate(tests, 1):
        try:
            result = in_bounds(g, row, col)
        except Exception as e:
            result = f"ERROR: {type(e).__name__}: {e}"
        size = f"{len(g)}x{len(g[0])} grid"
        if result == expected:
            print(f"Test {i}: PASSED  ({row}, {col}) in a {size} -> {result}")
        else:
            print(f"Test {i}: FAILED  ({row}, {col}) in a {size} -> {result} (expected {expected})")
            all_passed = False

    print("-" * 40)
    if all_passed:
        print("ALL TESTS PASSED! Great job!")
    else:
        print("Some tests failed. Keep trying!")
    return all_passed


if __name__ == "__main__":
    run_tests()
