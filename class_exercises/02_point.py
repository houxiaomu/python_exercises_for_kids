"""
=== Exercise 02: Points on a Map ===

TASK:
Write a Point class for a spot on a grid (like a treasure map).

1. __init__(x, y)      ->  save x and y
2. move(dx, dy)        ->  move the point: add dx to x, and dy to y
3. distance_to(other)  ->  return the straight-line distance to ANOTHER Point

NEW IDEA: an object can be given ANOTHER object!
    home = Point(0, 0)
    treasure = Point(3, 4)
    home.distance_to(treasure)    ->  5.0
Inside distance_to, `self` is home and `other` is treasure.
You can use other.x and other.y!

HOW TO FIND THE DISTANCE:
        treasure (3, 4)
           *
          /|
         / |  4 up
        /  |
       *---+
   home    3 across
   (0, 0)

    across = other.x - self.x
    up     = other.y - self.y
    distance = (across * across + up * up) ** 0.5

(** 0.5 means "square root". This is the Pythagorean theorem!)

EXAMPLES:
p = Point(1, 2)
p.x, p.y                       ->  1, 2
p.move(2, 3)                   (now p is at (3, 5))
Point(0, 0).distance_to(Point(3, 4))    ->  5.0
Point(1, 1).distance_to(Point(1, 1))    ->  0.0
"""


class Point:
    def __init__(self, x, y):
        # YOUR CODE HERE
        pass

    def move(self, dx, dy):
        # YOUR CODE HERE
        pass

    def distance_to(self, other):
        # YOUR CODE HERE
        pass


# ============ TEST CODE (DO NOT MODIFY) ============
def run_tests():
    print("Testing Point...")
    print("-" * 40)

    all_passed = True
    test_num = 0

    def check(label, get_result, expected):
        nonlocal all_passed, test_num
        test_num += 1
        try:
            result = get_result()
        except Exception as e:
            result = f"ERROR: {type(e).__name__}: {e}"
        if result == expected:
            print(f"Test {test_num}: PASSED  {label} -> {result!r}")
        else:
            print(f"Test {test_num}: FAILED  {label} -> {result!r} (expected {expected!r})")
            all_passed = False

    p = Point(1, 2)
    check("Point(1, 2) x and y", lambda: (p.x, p.y), (1, 2))
    check("after move(2, 3)", lambda: (p.move(2, 3), (p.x, p.y))[1], (3, 5))
    check("after move(-3, -5)", lambda: (p.move(-3, -5), (p.x, p.y))[1], (0, 0))

    check("(0,0) to (3,4)", lambda: Point(0, 0).distance_to(Point(3, 4)), 5.0)
    check("(3,4) to (0,0)", lambda: Point(3, 4).distance_to(Point(0, 0)), 5.0)
    check("(1,1) to (1,1)", lambda: Point(1, 1).distance_to(Point(1, 1)), 0.0)
    check("(2,3) to (8,11)", lambda: Point(2, 3).distance_to(Point(8, 11)), 10.0)
    check("(0,0) to (0,-7)", lambda: Point(0, 0).distance_to(Point(0, -7)), 7.0)

    a = Point(0, 0)
    b = Point(0, 0)
    check("move a, then distance to b", lambda: (a.move(5, 12), a.distance_to(b))[1], 13.0)

    print("-" * 40)
    if all_passed:
        print("ALL TESTS PASSED! Great job!")
    else:
        print("Some tests failed. Keep trying!")
    return all_passed


if __name__ == "__main__":
    run_tests()
