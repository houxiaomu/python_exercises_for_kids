"""
=== Project 03: Escape the Maze (Final Challenge!) ===

TASK:
Find the FEWEST steps to get from S (start) to E (exit) in a maze.
Return the number of steps, or -1 if there is no way out.

The maze is a list of strings (a 2D grid, like array_exercises!):
    "S"  start          "E"  exit
    "."  open floor     "#"  wall - you can't walk through it

You can step UP, DOWN, LEFT or RIGHT (not diagonally) - each step counts 1.

EXAMPLE:
    maze = ["S.#.",
            ".##.",
            "...E"]

    S . # .          Best path:  S
    . # # .                      down, down, right, right, right
    . . . E                      ->  5 steps

MORE EXAMPLES:
["SE"]           ->  1
["S#E"]          ->  -1     (the wall blocks the only way)

THE IDEA: SPREAD OUT LIKE WATER (this is called "breadth-first search")
Pour water on S. Each second, it spreads ONE step in every open direction.
The first moment the water touches E, that's the shortest path!

It's the same "level by level" idea as tree_exercises/06_level_order.py
and grid_exercises/05_fire_spreads.py:
first everything 1 step away, then everything 2 steps away, and so on.
And just like there, a QUEUE keeps things in the right order.

THE PLAN:
1. Find where S is (loop over every row and column)
2. queue = [(start_row, start_col, 0)]       # (row, col, steps so far)
   seen  = {(start_row, start_col)}          # a SET of places already reached
3. While the queue is not empty:
       take the FRONT item:  row, col, steps = queue.pop(0)
       if this square is "E":  return steps
       for each of the 4 directions (row+1, col), (row-1, col), ...:
           if that square is INSIDE the grid, is NOT a wall,
           and is NOT in seen yet:
               add it to seen, and add (new_row, new_col, steps + 1) to the queue
4. Queue is empty and you never reached E?  return -1

WHY THE `seen` SET?
Without it, you would walk back and forth between two squares forever!
"""


def shortest_path(maze):
    """
    Find the fewest steps from S to E.

    Args:
        maze: a list of strings, all the same length, with exactly one S and one E
    Returns:
        The number of steps, or -1 if E can't be reached
    """
    # YOUR CODE HERE

    return None


# ============ TEST CODE (DO NOT MODIFY) ============
def run_tests():
    print("Testing shortest_path()...")
    print("-" * 40)

    tests = [
        ("example", ["S.#.",
                     ".##.",
                     "...E"], 5),
        ("tiny", ["SE"], 1),
        ("wall in the way", ["S#E"], -1),
        ("winding path", ["S.....",
                          "#####.",
                          "......",
                          ".#####",
                          "....E."], 18),
        ("two ways, pick the short one", ["S...#",
                                          ".##.#",
                                          "....E"], 6),
        ("open field", ["S...",
                        "....",
                        "...E"], 5),
        ("exit boxed in", ["S.#",
                           "..#",
                           "##E"], -1),
    ]

    all_passed = True
    for i, (label, maze, expected) in enumerate(tests, 1):
        try:
            result = shortest_path(maze)
        except Exception as e:
            result = f"ERROR: {type(e).__name__}: {e}"
        if result == expected:
            print(f"Test {i}: PASSED  {label} -> {result}")
        else:
            print(f"Test {i}: FAILED  {label} -> {result} (expected {expected})")
            for row in maze:
                print(f"           {row}")
            all_passed = False

    print("-" * 40)
    if all_passed:
        print("ALL TESTS PASSED! You escaped every maze!")
        print("You've finished Level 2. You are a real programmer now!")
    else:
        print("Some tests failed. Keep trying!")
    return all_passed


if __name__ == "__main__":
    run_tests()
