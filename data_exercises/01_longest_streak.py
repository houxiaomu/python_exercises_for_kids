"""
=== Exercise 01: Longest Rising Streak ===

TASK:
Find the length of the LONGEST streak of numbers that keep going UP.
Each number in a streak must be BIGGER than the one right before it.

Imagine these are your daily scores in a game.
What is the most days in a row your score kept getting better?

EXAMPLES:
[1, 2, 3, 1, 2]        ->  3     (1, 2, 3)
[5, 4, 3, 2, 1]        ->  1     (no number goes up, so each streak is 1)
[1, 3, 2, 4, 6, 8]     ->  4     (2, 4, 6, 8)
[3, 3, 3]              ->  1     (equal is NOT going up)
[7]                    ->  1
[]                     ->  0

HINT:
- Keep TWO counters:
  - `current`  = length of the streak you are in right now
  - `longest`  = the best streak you have seen so far
- Start from the SECOND number and compare it with the one before it:
  numbers[i] > numbers[i - 1]  ->  the streak continues, current += 1
  otherwise                    ->  the streak breaks, current = 1
- After each step, update longest if current is bigger
- Don't forget the empty list!
"""


def longest_streak(numbers):
    """
    Find the length of the longest rising streak.

    Args:
        numbers: a list of numbers (can be empty)
    Returns:
        The length of the longest rising streak
    """
    # YOUR CODE HERE
    before = 0
    longest = 0
    current = 0
    for i in numbers:
        if i > before:
            current = current + 1
        else:
            current = 1
        before = i
        if current > longest:
            longest = current

    return longest


# ============ TEST CODE (DO NOT MODIFY) ============
def run_tests():
    print("Testing longest_streak()...")
    print("-" * 40)

    tests = [
        ([1, 2, 3, 1, 2], 3),
        ([5, 4, 3, 2, 1], 1),
        ([1, 3, 2, 4, 6, 8], 4),
        ([3, 3, 3], 1),
        ([7], 1),
        ([], 0),
        ([1, 2, 3, 4, 5], 5),
        ([1, 2, 1, 2, 3, 1, 2], 3),
        ([10, 20, 5, 6], 2),
    ]

    all_passed = True
    for i, (input_list, expected) in enumerate(tests, 1):
        result = longest_streak(input_list)
        if result == expected:
            print(f"Test {i}: PASSED  {input_list} -> {result}")
        else:
            print(f"Test {i}: FAILED  {input_list} -> {result} (expected {expected})")
            all_passed = False

    print("-" * 40)
    if all_passed:
        print("ALL TESTS PASSED! Great job!")
    else:
        print("Some tests failed. Keep trying!")
    return all_passed


if __name__ == "__main__":
    run_tests()
