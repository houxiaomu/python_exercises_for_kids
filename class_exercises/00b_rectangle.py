"""
=== Exercise 0b: Rectangle ===

TASK:
Write a Rectangle class:
1. __init__(width, height)  ->  save them as self.width and self.height
2. area()                   ->  return width * height
3. perimeter()              ->  return the distance all the way around
                                (2 * width + 2 * height)
4. is_square()              ->  return True if width and height are equal,
                                otherwise False

EXAMPLES:
r = Rectangle(4, 3)
r.area()        ->  12
r.perimeter()   ->  14
r.is_square()   ->  False

s = Rectangle(5, 5)
s.area()        ->  25
s.is_square()   ->  True

HINT:
- Look back at 00a_dog.py if you forget how a class works
- Inside a method, use self.width and self.height
  (just `width` will NOT work there - it only exists inside __init__!)
"""


class Rectangle:
    def __init__(self, width, height):
        # YOUR CODE HERE
        self.width = width
        self.height = height
        pass

    def area(self):
        # YOUR CODE HERE
        return self.width * self.height

    def perimeter(self):
        # YOUR CODE HERE
        return (self.height + self.width) * 2

    def is_square(self):
        # YOUR CODE HERE
        return self.width == self.height


# ============ TEST CODE (DO NOT MODIFY) ============
def run_tests():
    print("Testing Rectangle...")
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

    r = Rectangle(4, 3)
    s = Rectangle(5, 5)
    thin = Rectangle(1, 10)

    check("Rectangle(4, 3).width", lambda: r.width, 4)
    check("Rectangle(4, 3).height", lambda: r.height, 3)
    check("Rectangle(4, 3).area()", lambda: r.area(), 12)
    check("Rectangle(4, 3).perimeter()", lambda: r.perimeter(), 14)
    check("Rectangle(4, 3).is_square()", lambda: r.is_square(), False)
    check("Rectangle(5, 5).area()", lambda: s.area(), 25)
    check("Rectangle(5, 5).perimeter()", lambda: s.perimeter(), 20)
    check("Rectangle(5, 5).is_square()", lambda: s.is_square(), True)
    check("Rectangle(1, 10).area()", lambda: thin.area(), 10)
    check("Rectangle(1, 10).perimeter()", lambda: thin.perimeter(), 22)

    print("-" * 40)
    if all_passed:
        print("ALL TESTS PASSED! Great job!")
    else:
        print("Some tests failed. Keep trying!")
    return all_passed


if __name__ == "__main__":
    run_tests()
