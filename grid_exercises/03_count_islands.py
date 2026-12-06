"""
=== Exercise 03: Count the Islands ===

TASK:
A map shows land "#" and water ".". An ISLAND is a group of land squares
connected up/down/left/right (diagonal does NOT count).
Return how many islands there are.

EXAMPLE:
    # # . . .
    # . . . #          Island 1: the 3 squares in the top-left
    . . # . #          Island 2: the 2 squares on the right
    . . . . .          Island 3: the single square in the middle
                       ->  3

MORE EXAMPLES:
["....."]          ->  0       (all water)
["###", "###"]     ->  1       (one big island)
["#.", ".#"]       ->  2       (diagonal doesn't connect them!)

THE IDEA:
Walk over every square of the map. When you find land you have NEVER
seen before, you've found a NEW island: count it, then EXPLORE the whole
island so you won't count it again.

Exploring is just like flood fill - but instead of painting, you put every
square you reach into a SET called seen:

    seen = set()

    def explore(row, col):
        add (row, col) to seen
        for each neighbor:
            if it's inside the map, is land, and is NOT in seen:
                explore(...it...)

(Yes, you can write a function INSIDE another function. It can use the
grid and seen from the outside function.)

This seen set is the same trick you'll use in the maze project!
"""


def in_bounds(grid, row, col):
    """Check if (row, col) is inside the grid. You don't need to change this."""
    return 0 <= row < len(grid) and 0 <= col < len(grid[0])


def count_islands(grid):
    """
    Count the islands on a map.

    Args:
        grid: a list of strings made of "#" (land) and "." (water)
    Returns:
        The number of islands
    """
    # YOUR CODE HERE
    count = 0

    return count


# ============ TEST CODE (DO NOT MODIFY) ============
def run_tests():
    print("Testing count_islands()...")
    print("-" * 40)

    tests = [
        ("example", ["##...",
                     "#...#",
                     "..#.#",
                     "....."], 3),
        ("all water", ["....."], 0),
        ("one big island", ["###",
                            "###"], 1),
        ("diagonal doesn't count", ["#.",
                                    ".#"], 2),
        ("a ring is one island", ["#####",
                                  "#...#",
                                  "#.#.#",
                                  "#...#",
                                  "#####"], 2),
        ("a snake", ["#....",
                     "####.",
                     "...#.",
                     ".###.",
                     ".#..."], 1),
        ("checkerboard", ["#.#",
                          ".#.",
                          "#.#"], 5),
    ]

    all_passed = True
    for i, (label, grid, expected) in enumerate(tests, 1):
        try:
            result = count_islands(grid)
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
