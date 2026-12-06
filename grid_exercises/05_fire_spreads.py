"""
=== Exercise 05: The Fire Spreads (Challenge!) ===

TASK:
A forest map has fire "F", trees "T" and empty ground ".".
Every minute, the fire spreads from each burning square to the trees
right next to it (up/down/left/right). Those trees catch fire.

Return how many MINUTES until every tree has burned.
    - If some tree can NEVER be reached by the fire, return -1.
    - If there are no trees at all, return 0.

EXAMPLE:
    start        minute 1     minute 2     minute 3     minute 4
    F T T        F F T        F F F        F F F        F F F
    . T .        . T .        . F .        . F .        . F .
    T T .        T T .        T T .        T F .        F F .
                                                        ->  4

MORE EXAMPLES:
["FT.T"]     ->  -1      (the last tree is cut off by empty ground)
["F.."]      ->  0       (no trees, nothing to burn)
["FTTTF"]    ->  2       (two fires burn from both ends at the same time)

LEVEL BY LEVEL - AGAIN!
Remember tree_exercises/06_level_order.py? You handled ONE WHOLE LEVEL
of the tree each time around the loop. Here, one level = one minute:

    burning = [every square that is "F" at the start]
    minutes = 0
    loop:
        next_burning = []
        for each square in burning:
            for each neighbor that is a tree that hasn't burned yet:
                set it on fire, and add it to next_burning
        if next_burning is empty: stop - the fire is out
        minutes += 1
        burning = next_burning

Then check: is there any "T" left? If so, return -1.

HINT:
Strings can't be changed, so first make a copy you CAN change:
    forest = [list(row) for row in grid]
Now forest[r][c] = "F" works.
"""


def in_bounds(grid, row, col):
    """Check if (row, col) is inside the grid. You don't need to change this."""
    return 0 <= row < len(grid) and 0 <= col < len(grid[0])


def fire_spreads(grid):
    """
    Work out how many minutes until every tree has burned.

    Args:
        grid: a list of strings made of "F", "T" and "."
    Returns:
        The number of minutes, or -1 if some tree never burns
    """
    # YOUR CODE HERE

    return None


# ============ TEST CODE (DO NOT MODIFY) ============
def run_tests():
    print("Testing fire_spreads()...")
    print("-" * 40)

    tests = [
        ("example", ["FTT",
                     ".T.",
                     "TT."], 4),
        ("cut off", ["FT.T"], -1),
        ("no trees", ["F.."], 0),
        ("two fires", ["FTTTF"], 2),
        ("no fire", ["TT"], -1),
        ("fire in the middle", ["TTT",
                                "TFT",
                                "TTT"], 2),
        ("a long way round", ["FTTTT",
                              "....T",
                              "TTTTT"], 10),
        ("one tree hiding", ["FTT",
                             "TTT",
                             "TT.",
                             "..T"], -1),
    ]

    all_passed = True
    for i, (label, grid, expected) in enumerate(tests, 1):
        try:
            result = fire_spreads(grid)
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
        print("You're ready for project_exercises/03_maze.py - it's the same idea!")
    else:
        print("Some tests failed. Keep trying!")
    return all_passed


if __name__ == "__main__":
    run_tests()
