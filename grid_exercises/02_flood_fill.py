"""
=== Exercise 02: Paint Bucket (Flood Fill) ===

TASK:
You know the PAINT BUCKET tool in drawing apps? Click one square, and it
fills the whole connected area of the same color. Let's build it!

Starting at (row, col), change that square AND every square connected to it
(up/down/left/right) that has the SAME color, to new_color.
Change the grid itself, then return it.

This grid is a list of LISTS (not strings), so you can change it:
    grid[1][2] = "o"

EXAMPLE:  flood_fill(grid, 0, 0, "o")
    . . # .                o o # .
    . # # .       ->       o # # .
    # . . .                # . . .

    The 3 dots in the top-left are connected, so they all turn into "o".
    The other dots are cut off by the "#" walls, so they stay.

MORE EXAMPLES (same grid):
flood_fill(grid, 0, 2, "X")  ->  the 3 connected "#" squares become "X"
                                 (the "#" at the bottom-left is not connected)

THE RECURSIVE IDEA:
    def flood_fill(grid, row, col, new_color):
        old_color = grid[row][col]
        ...paint this square...
        ...for each neighbor that is inside the grid and is old_color:
               flood_fill(grid, neighbor_row, neighbor_col, new_color)
        return grid

Each square paints itself, then asks its neighbors to do the same.
Like a rumor spreading through a class!

WATCH OUT:
What if new_color is the SAME as old_color? Painting "." with "." changes
nothing, so the neighbors still look unpainted... and the recursion never
stops! Check for this first and just return the grid.
"""


def in_bounds(grid, row, col):
    """Check if (row, col) is inside the grid. You don't need to change this."""
    return 0 <= row < len(grid) and 0 <= col < len(grid[0])


def flood_fill(grid, row, col, new_color):
    """
    Paint the connected area around (row, col) with new_color.

    Args:
        grid: a list of lists of single characters
        row: the starting row
        col: the starting column
        new_color: the character to paint with
    Returns:
        The same grid, after painting
    """
    # YOUR CODE HERE

    return grid


# ============ TEST CODE (DO NOT MODIFY) ============
def run_tests():
    print("Testing flood_fill()...")
    print("-" * 40)

    picture = ["..#.",
               ".##.",
               "#..."]
    tests = [
        ("fill the top-left dots", picture, 0, 0, "o",
         ["oo#.",
          "o##.",
          "#..."]),
        ("fill the walls", picture, 0, 2, "X",
         ["..X.",
          ".XX.",
          "#..."]),
        ("fill the right side", picture, 2, 3, "~",
         ["..#~",
          ".##~",
          "#~~~"]),
        ("fill a single square", picture, 2, 0, "@",
         ["..#.",
          ".##.",
          "@..."]),
        ("same color - nothing changes", picture, 0, 0, ".",
         ["..#.",
          ".##.",
          "#..."]),
        ("fill everything", ["...",
                             "...",
                             "..."], 1, 1, "*",
         ["***",
          "***",
          "***"]),
        ("a winding path", ["#.###",
                            "#.#.#",
                            "#...#",
                            "####."], 0, 1, "o",
         ["#o###",
          "#o#o#",
          "#ooo#",
          "####."]),
    ]

    all_passed = True
    for i, (label, start, row, col, color, expected) in enumerate(tests, 1):
        grid = [list(line) for line in start]
        try:
            result = flood_fill(grid, row, col, color)
            if isinstance(result, list) and all(isinstance(r, list) for r in result):
                result = ["".join(r) for r in result]
        except RecursionError:
            result = "ERROR: RecursionError - your recursion never stopped!"
        except Exception as e:
            result = f"ERROR: {type(e).__name__}: {e}"
        if result == expected:
            print(f"Test {i}: PASSED  {label}")
        else:
            print(f"Test {i}: FAILED  {label}: fill ({row}, {col}) with {color!r}")
            print(f"         start    {start}")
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
