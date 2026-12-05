"""
=== Exercise 06: Group Anagrams (Challenge!) ===

TASK:
Two words are ANAGRAMS if they use exactly the same letters.
    "listen" and "silent"  ->  anagrams!
    "cat" and "act"        ->  anagrams!

Put the words into groups of anagrams.
Return a LIST of groups (each group is a list of words).
- Words inside a group keep their original order
- Groups are in the order their FIRST word appeared

EXAMPLES:
["cat", "dog", "act", "god", "tac"]
    ->  [["cat", "act", "tac"], ["dog", "god"]]

["listen", "silent", "hello"]
    ->  [["listen", "silent"], ["hello"]]

[]  ->  []

THE TRICK:
If you SORT the letters of a word, all anagrams look the same!
    sorted("cat")  ->  ["a", "c", "t"]
    sorted("act")  ->  ["a", "c", "t"]
    "".join(sorted("tac"))  ->  "act"
So "act" can be the KEY for the whole group.

In THIS exercise you MAY use sorted() - but only on the letters of a word.

HINT:
- Use a dictionary:  key -> list of words
      groups["act"] = ["cat", "act", "tac"]
- For each word, make its key, then add the word to that key's list
  (just like 01_group_by_first_letter.py!)
- At the end, return list(groups.values())
  (dictionaries remember the order keys were added)
"""


def group_anagrams(words):
    """
    Group words that are anagrams of each other.

    Args:
        words: a list of lowercase words
    Returns:
        A list of groups (lists of words)
    """
    # YOUR CODE HERE
    groups = {}

    return []


# ============ TEST CODE (DO NOT MODIFY) ============
def run_tests():
    print("Testing group_anagrams()...")
    print("-" * 40)

    tests = [
        (["cat", "dog", "act", "god", "tac"], [["cat", "act", "tac"], ["dog", "god"]]),
        (["listen", "silent", "hello"], [["listen", "silent"], ["hello"]]),
        ([], []),
        (["a"], [["a"]]),
        (["abc", "def", "ghi"], [["abc"], ["def"], ["ghi"]]),
        (["stop", "pots", "tops", "spot", "post", "opts"],
         [["stop", "pots", "tops", "spot", "post", "opts"]]),
        (["tea", "eat", "ate", "tan", "nat", "bat"],
         [["tea", "eat", "ate"], ["tan", "nat"], ["bat"]]),
    ]

    all_passed = True
    for i, (words, expected) in enumerate(tests, 1):
        result = group_anagrams(words)
        if result == expected:
            print(f"Test {i}: PASSED  {words} -> {result}")
        else:
            print(f"Test {i}: FAILED  {words}")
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
