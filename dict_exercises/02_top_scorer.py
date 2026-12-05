"""
=== Exercise 02: Who Has the Top Score? ===

TASK:
You have a dictionary of player -> score.
Return the NAME of the player with the HIGHEST score.
Do NOT use max()!

If two players tie, return the one that comes FIRST in the dictionary.
If the dictionary is empty, return None.

EXAMPLES:
{"Amy": 80, "Ben": 95, "Cal": 70}     ->  "Ben"
{"Amy": 90, "Ben": 90}                ->  "Amy"    (tie, Amy is first)
{"Zoe": 5}                            ->  "Zoe"
{}                                    ->  None

THIS IS find_max AGAIN!
Same idea as list_exercises/00a_find_max.py,
but now you need to remember TWO things while you loop:
    - the best score so far
    - WHO got that score

HINT:
- Set best_name = None and best_score = None
- Loop with:  for name, score in scores.items():
- If best_score is None OR score > best_score:
      update BOTH best_name and best_score
"""


def top_scorer(scores):
    """
    Find the player with the highest score.

    Args:
        scores: a dictionary of name -> score
    Returns:
        The name with the highest score, or None if empty
    """
    # YOUR CODE HERE
    # DO NOT use max()!
    best_name = None

    return best_name


# ============ TEST CODE (DO NOT MODIFY) ============
def run_tests():
    print("Testing top_scorer()...")
    print("-" * 40)

    tests = [
        ({"Amy": 80, "Ben": 95, "Cal": 70}, "Ben"),
        ({"Amy": 90, "Ben": 90}, "Amy"),
        ({"Zoe": 5}, "Zoe"),
        ({}, None),
        ({"A": -5, "B": -2, "C": -9}, "B"),
        ({"Tom": 10, "Sam": 20, "Max": 30}, "Max"),
        ({"Tom": 30, "Sam": 20, "Max": 30}, "Tom"),
    ]

    all_passed = True
    for i, (scores, expected) in enumerate(tests, 1):
        result = top_scorer(scores)
        if result == expected:
            print(f"Test {i}: PASSED  {scores} -> {result!r}")
        else:
            print(f"Test {i}: FAILED  {scores} -> {result!r} (expected {expected!r})")
            all_passed = False

    print("-" * 40)
    if all_passed:
        print("ALL TESTS PASSED! Great job!")
    else:
        print("Some tests failed. Keep trying!")
    return all_passed


if __name__ == "__main__":
    run_tests()
