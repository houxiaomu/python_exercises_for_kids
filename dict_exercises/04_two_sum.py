"""
=== Exercise 04: Two Sum ===

TASK:
Find TWO different positions in the list whose numbers add up to `target`.
Return the positions as a tuple (i, j) with i < j.

There is always EXACTLY ONE answer.

EXAMPLES:
[2, 7, 11, 15],  target 9    ->  (0, 1)     because 2 + 7 = 9
[3, 2, 4],       target 6    ->  (1, 2)     because 2 + 4 = 6
[3, 3],          target 6    ->  (0, 1)
[1, 5, 8, 3],    target 4    ->  (0, 3)     because 1 + 3 = 4

THE SLOW WAY:
Check every pair with a loop inside a loop. This works,
but with 1000 numbers that's about 500,000 checks!

THE SMART WAY (use a dictionary!):
Walk through the list ONCE. For each number, ask:
    "What number do I NEED to reach the target?"
    needed = target - number
If you have SEEN `needed` before, you found the answer!
Use a dictionary to remember:  number -> the position you saw it at

Let's try [2, 7, 11, 15], target 9:
    i=0, number=2, need 7. Seen 7? No.  Remember {2: 0}
    i=1, number=7, need 2. Seen 2? YES at position 0!  ->  (0, 1)

HINT:
- seen = {}
- for i in range(len(numbers)):
      needed = target - numbers[i]
      if needed in seen:  ... return the answer
      otherwise, remember this number: seen[numbers[i]] = i
- Try the slow way first if you like - then try the smart way!
"""


def two_sum(numbers, target):
    """
    Find two positions whose numbers add up to target.

    Args:
        numbers: a list of numbers
        target: the sum we want
    Returns:
        A tuple (i, j) with i < j
    """
    # YOUR CODE HERE
    seen = {}

    return None


# ============ TEST CODE (DO NOT MODIFY) ============
def run_tests():
    print("Testing two_sum()...")
    print("-" * 40)

    tests = [
        ([2, 7, 11, 15], 9, (0, 1)),
        ([3, 2, 4], 6, (1, 2)),
        ([3, 3], 6, (0, 1)),
        ([1, 5, 8, 3], 4, (0, 3)),
        ([10, -2, 5, 7], 3, (1, 2)),
        ([0, 4, 3, 0], 0, (0, 3)),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 19, (8, 9)),
    ]

    all_passed = True
    for i, (numbers, target, expected) in enumerate(tests, 1):
        result = two_sum(numbers, target)
        if result == expected:
            print(f"Test {i}: PASSED  {numbers}, target {target} -> {result}")
        else:
            print(f"Test {i}: FAILED  {numbers}, target {target} -> {result} (expected {expected})")
            all_passed = False

    print("-" * 40)
    if all_passed:
        print("ALL TESTS PASSED! Great job!")
    else:
        print("Some tests failed. Keep trying!")
    return all_passed


if __name__ == "__main__":
    run_tests()
