"""
=== Exercise 04: The Biggest Island ===

TASK:
Same map as last time: "#" is land, "." is water.
Return the SIZE (number of squares) of the BIGGEST island.
If there is no land at all, return 0.

EXAMPLE:
    # . . # #
    . . . # #          Island sizes: 1, 5 and 1
    # . . . #          ->  5

MORE EXAMPLES:
["....."]           ->  0
["#.#", "#.#"]      ->  2
["###", "###"]      ->  6

FIND THE MAX - AGAIN!
You've found the max in a list, a dictionary, a table, a linked list
and a tree. Now: the max of island sizes. Same idea, new kind of data!

HINT:
Change your explore() from last time so it RETURNS how many squares it
explored:
    size = 1                       # this square
    for each new land neighbor:
        size += explore(...)       # plus everything explored from there
    return size

Then each time you find a new island, compare its size with the biggest so far.
"""


def in_bounds(grid, row, col):
    """Check if (row, col) is inside the grid. You don't need to change this."""
    return 0 <= row < len(grid) and 0 <= col < len(grid[0])


def biggest_island(grid):
    """
    Find the size of the biggest island.

    Args:
        grid: a list of strings made of "#" (land) and "." (water)
    Returns:
        The number of squares in the biggest island (0 if there is no land)
    """
    # YOUR CODE HERE
    biggest = 0

    return biggest


# ============ TEST CODE (DO NOT MODIFY) ============
def run_tests():
    print("Testing biggest_island()...")
    print("-" * 40)

    tests = [
        ("example", ["#..##",
                     "...##",
                     "#...#"], 5),
        ("all water", ["....."], 0),
        ("two the same", ["#.#",
                          "#.#"], 2),
        ("one big island", ["###",
                            "###"], 6),
        ("biggest is last", ["#.....",
                             "...###",
                             "#..#.#",
                             "...###"], 8),
        ("a single square", ["#"], 1),
        ("diagonal doesn't count", ["#.#",
                                    ".#.",
                                    "#.#"], 1),
    ]

    all_passed = True
    for i, (label, grid, expected) in enumerate(tests, 1):
        try:
            result = biggest_island(grid)
        except Exception as e:
            result = f"ERROR: {type(e).__name__}: {e}"
        if result == expected:
            print(f"Test {i}: PASSED  {label} -> {result}")
        else:
            print(f"Test {i}: FAILED  {label} -> {result} (expected {expected})")
            for row in grid:
                print(f"           {row}")
            all_passed = False

    print("-" * 40)
    if all_passed:
        print("ALL TESTS PASSED! Great job!")
    else:
        print("Some tests failed. Keep trying!")
    return all_passed


if __name__ == "__main__":
    run_tests()
