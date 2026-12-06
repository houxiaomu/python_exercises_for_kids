r"""
=== Exercise 01: Text to Number (Safely!) ===

TASK:
Data from files is TEXT, and real data is MESSY. Turn a piece of text
into a number - without ever crashing:
    - a whole number      ->  an int        "42"   ->  42
    - a decimal number    ->  a float       "3.5"  ->  3.5
    - anything else       ->  None          "n/a"  ->  None
Spaces around the number are fine:     " 7 "  ->  7

EXAMPLES:
to_number("42")      ->  42
to_number(" 7 ")     ->  7
to_number("-4")      ->  -4
to_number("91.5")    ->  91.5
to_number("")        ->  None       (someone left it empty)
to_number("n/a")     ->  None       ("not available")
to_number("12abc")   ->  None

HINT:
Remember try / except from program_exercises/00c_ask_number.py?
    1. strip the text
    2. TRY int(text) - if it works, return it
    3. if that failed, TRY float(text) - if it works, return it
    4. if both failed, return None

Why try int first? Because float("42") gives 42.0, but we want 42.

WHY None?
None means "there's no value here". It's different from 0!
A missing test score is NOT a score of 0 - that would be unfair.
"""


def to_number(text):
    """
    Turn text into an int or float, or None if it isn't a number.

    Args:
        text: a string from a file
    Returns:
        An int, a float, or None
    """
    # YOUR CODE HERE

    return None


# ============ TEST CODE (DO NOT MODIFY) ============
def run_tests():
    print("Testing to_number()...")
    print("-" * 40)

    tests = [
        ("42", 42),
        (" 7 ", 7),
        ("-4", -4),
        ("0", 0),
        ("91.5", 91.5),
        ("-0.5", -0.5),
        ("", None),
        ("   ", None),
        ("n/a", None),
        ("abc", None),
        ("12abc", None),
    ]

    all_passed = True
    for i, (text, expected) in enumerate(tests, 1):
        try:
            result = to_number(text)
        except Exception as e:
            result = f"ERROR: {type(e).__name__}: {e}"
        if result == expected and type(result) is type(expected):
            print(f"Test {i}: PASSED  to_number({text!r}) -> {result!r}")
        else:
            note = ""
            if result == expected:
                note = f" - should be {type(expected).__name__}, not {type(result).__name__}"
            print(f"Test {i}: FAILED  to_number({text!r}) -> {result!r} (expected {expected!r}){note}")
            all_passed = False

    print("-" * 40)
    if all_passed:
        print("ALL TESTS PASSED! Great job!")
    else:
        print("Some tests failed. Keep trying!")
    return all_passed


if __name__ == "__main__":
    run_tests()
