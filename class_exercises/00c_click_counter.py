"""
=== Exercise 0c: Click Counter ===

Objects can REMEMBER things and CHANGE over time.
Think of a clicker that counts people coming into a theme park.
Every click adds 1. A reset button sets it back to 0.

TASK:
Write a ClickCounter class:
1. __init__()     ->  the count starts at 0  (save it as self.count)
2. click()        ->  add 1 to the count
3. get_count()    ->  return the current count
4. reset()        ->  set the count back to 0

EXAMPLES:
c = ClickCounter()
c.get_count()    ->  0
c.click()
c.click()
c.click()
c.get_count()    ->  3
c.reset()
c.get_count()    ->  0

Two counters are SEPARATE objects:
a = ClickCounter()
b = ClickCounter()
a.click()
a.get_count()    ->  1
b.get_count()    ->  0     (b has its own count!)

HINT:
- click() changes self.count - it does not need to return anything
- self.count += 1
"""


class ClickCounter:
    def __init__(self):
        # YOUR CODE HERE
        self.count = 0
        pass

    def click(self):
        # YOUR CODE HERE
        self.count += 1

    def get_count(self):
        # YOUR CODE HERE
        return self.count

    def reset(self):
        # YOUR CODE HERE
        self.count = 0
        pass


# ============ TEST CODE (DO NOT MODIFY) ============
def run_tests():
    print("Testing ClickCounter...")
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

    def click_times(counter, n):
        for _ in range(n):
            counter.click()
        return counter.get_count()

    c = ClickCounter()
    check("new counter", lambda: c.get_count(), 0)
    check("after 3 clicks", lambda: click_times(c, 3), 3)
    check("after 2 more clicks", lambda: click_times(c, 2), 5)
    check("after reset", lambda: (c.reset(), c.get_count())[1], 0)
    check("click after reset", lambda: click_times(c, 1), 1)

    a = ClickCounter()
    b = ClickCounter()
    check("a after 4 clicks", lambda: click_times(a, 4), 4)
    check("b is separate from a", lambda: b.get_count(), 0)
    check("100 clicks", lambda: click_times(ClickCounter(), 100), 100)

    print("-" * 40)
    if all_passed:
        print("ALL TESTS PASSED! Great job!")
    else:
        print("Some tests failed. Keep trying!")
    return all_passed


if __name__ == "__main__":
    run_tests()
