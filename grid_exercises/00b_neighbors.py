"""
=== Exercise 0b: Who Are My Neighbors? ===

TASK:
Return a list of the NEIGHBORS of (row, col): the squares one step
UP, DOWN, LEFT and RIGHT - but only the ones that are inside the grid.
Each neighbor is a tuple (row, col). Any order is fine.

    . . . .
    . . U .          The neighbors of X at (1, 2):
    . L X R              U = (0, 2)     D = (2, 2)
    . . D .              L = (1, 1)     R = (1, 3)

EXAMPLES (a grid with 3 rows and 4 columns):
neighbors(grid, 1, 1)  ->  [(0, 1), (2, 1), (1, 0), (1, 2)]   all 4
neighbors(grid, 0, 0)  ->  [(1, 0), (0, 1)]                   a corner has 2
neighbors(grid, 0, 2)  ->  [(1, 2), (0, 1), (0, 3)]           an edge has 3

A NEAT TRICK:
Instead of writing 4 almost-the-same if statements, loop over the
4 directions as (change in row, change in col):

    for d_row, d_col in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        new_row = row + d_row
        new_col = col + d_col
        ...

in_bounds() is already written for you below (you built it in 0a!).
"""


def in_bounds(grid, row, col):
    """Check if (row, col) is inside the grid. You don't need to change this."""
    return 0 <= row < len(grid) and 0 <= col < len(grid[0])


def neighbors(grid, row, col):
    """
    Find the up/down/left/right neighbors of a square.

    Args:
        grid: a list of strings (all the same length)
        row: the row number
        col: the column number
    Returns:
        A list of (row, col) tuples that are inside the grid
    """
    # YOUR CODE HERE
    result = []

    return result


# ============ TEST CODE (DO NOT MODIFY) ============
def run_tests():
    print("Testing neighbors()...")
    print("-" * 40)

    grid = ["S.#.",
            ".##.",
            "...E"]
    tests = [
        (grid, 1, 1, [(0, 1), (2, 1), (1, 0), (1, 2)]),
        (grid, 0, 0, [(1, 0), (0, 1)]),
        (grid, 0, 2, [(1, 2), (0, 1), (0, 3)]),
        (grid, 2, 3, [(1, 3), (2, 2)]),
        (grid, 1, 3, [(0, 3), (2, 3), (1, 2)]),
        (["S.E"], 0, 1, [(0, 0), (0, 2)]),
        (["#"], 0, 0, []),
    ]

    all_passed = True
    for i, (g, row, col, expected) in enumerate(tests, 1):
        try:
            result = neighbors(g, row, col)
            ok = isinstance(result, list) and sorted(result) == sorted(expected)
        except Exception as e:
            result = f"ERROR: {type(e).__name__}: {e}"
            ok = False
        size = f"{len(g)}x{len(g[0])} grid"
        if ok:
            print(f"Test {i}: PASSED  neighbors of ({row}, {col}) in a {size} -> {result}")
        else:
            print(f"Test {i}: FAILED  neighbors of ({row}, {col}) in a {size} -> {result} "
                  f"(expected {expected}, any order)")
            all_passed = False

    print("-" * 40)
    if all_passed:
        print("ALL TESTS PASSED! Great job!")
    else:
        print("Some tests failed. Keep trying!")
    return all_passed


if __name__ == "__main__":
    run_tests()
