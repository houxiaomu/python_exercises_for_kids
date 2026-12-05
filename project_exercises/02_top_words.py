"""
=== Project 02: Most Common Words ===

TASK:
Find the `n` most common words in a piece of text.
Return a list of (word, count) tuples, MOST common first.

Rules:
1. Ignore upper/lower case:  "The" and "the" are the same word
2. Remove these punctuation marks:  .  ,  !  ?  ;  :
3. If two words have the SAME count, put them in alphabetical order
4. If there are fewer than n different words, return them all

EXAMPLES:
top_words("Hi hi HI. Bye, bye!", 2)   ->  [("hi", 3), ("bye", 2)]
top_words("b a c b a", 3)             ->  [("a", 2), ("b", 2), ("c", 1)]
                                          (a and b tie, so a comes first)

THE STEPS:
1. CLEAN:   make it lowercase, replace each punctuation mark with a space
            text.lower()          text.replace(".", " ")
2. SPLIT:   text.split() gives a list of words
3. COUNT:   a dictionary word -> count   (you've done this many times!)
4. SORT:    sort the (word, count) pairs
5. CUT:     keep only the first n         my_list[:n]

THE SORTING TRICK (rule 3):
A key function can return a TUPLE. Python compares tuples one item at a time:
the first items first, and only looks at the second items if the first ones tie.

    def sort_key(pair):
        word, count = pair
        return (-count, word)      # -count: bigger counts come FIRST
                                   # word:   ties go alphabetically

    sorted(counts.items(), key=sort_key)

counts.items() gives you the (word, count) pairs ready to sort!
"""


def top_words(text, n):
    """
    Find the n most common words.

    Args:
        text: a string
        n: how many words to return
    Returns:
        A list of (word, count) tuples, most common first
    """
    # YOUR CODE HERE

    return []


# ============ TEST CODE (DO NOT MODIFY) ============
STORY = """The little robot found a red ball in the park. The robot kicked the ball,
and the ball rolled down the hill. The robot ran after the ball! Was the robot
fast? Yes, the robot was very fast. A dog saw the ball and ran after it too.
The dog and the robot played with the red ball all day."""


def run_tests():
    print("Testing top_words()...")
    print("-" * 40)

    tests = [
        ("Hi hi HI. Bye, bye!", 2, [("hi", 3), ("bye", 2)]),
        ("b a c b a", 3, [("a", 2), ("b", 2), ("c", 1)]),
        ("one", 5, [("one", 1)]),
        ("", 3, []),
        ("Yes? Yes! No; no: maybe.", 3, [("no", 2), ("yes", 2), ("maybe", 1)]),
        (STORY, 3, [("the", 14), ("ball", 6), ("robot", 6)]),
        (STORY, 5, [("the", 14), ("ball", 6), ("robot", 6), ("and", 3), ("a", 2)]),
    ]

    all_passed = True
    for i, (text, n, expected) in enumerate(tests, 1):
        shown = "STORY" if text == STORY else repr(text)
        try:
            result = top_words(text, n)
        except Exception as e:
            result = f"ERROR: {type(e).__name__}: {e}"
        if result == expected:
            print(f"Test {i}: PASSED  top {n} of {shown} -> {result}")
        else:
            print(f"Test {i}: FAILED  top {n} of {shown}")
            print(f"         got      {result}")
            print(f"         expected {expected}")
            all_passed = False

    print("-" * 40)
    if all_passed:
        print("ALL TESTS PASSED! Great job!")
    else:
        print("Some tests failed. Keep trying!")
    return all_passed


if __name__ == "__main__":
    run_tests()
