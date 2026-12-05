"""
=== Exercise 02: Sort by Score (Unlock sorted()!) ===

You built bubble sort yourself in data_exercises. You know how sorting works.
So from now on, you are ALLOWED to use Python's sorted() and max()!

TASK:
Return the students' NAMES ordered from HIGHEST score to LOWEST.
If two students have the same score, keep them in their original order.

EXAMPLE DATA:
students = [
    {"name": "Amy", "class": "A", "score": 88},
    {"name": "Ben", "class": "B", "score": 72},
    {"name": "Cal", "class": "A", "score": 95},
]

EXAMPLE:
(the students above)  ->  ["Cal", "Amy", "Ben"]

THE PROBLEM:
sorted([3, 1, 2]) works for numbers. But how should Python sort DICTIONARIES?
You have to TELL it what to look at - with a `key` function.

    def get_score(student):
        return student["score"]

    sorted(students, key=get_score)                  # lowest score first
    sorted(students, key=get_score, reverse=True)    # highest score first

Python calls get_score on every student and sorts by what it gives back.
Notice: we write get_score WITHOUT () - we are giving Python the function
itself, not calling it.

The same trick works for max():
    max(students, key=get_score)   ->  the student with the best score

HINT:
1. Write a small function that returns a student's score
2. Sort with key=... and reverse=True
3. Pull the names out of the sorted list (like 00a_get_names.py)
"""


def sort_by_score(students):
    """
    Order student names from highest to lowest score.

    Args:
        students: a list of student dictionaries
    Returns:
        A list of names, best score first
    """
    # YOUR CODE HERE

    return []


# ============ TEST CODE (DO NOT MODIFY) ============
STUDENTS = [
    {"name": "Amy", "class": "A", "score": 88},
    {"name": "Ben", "class": "B", "score": 72},
    {"name": "Cal", "class": "A", "score": 95},
    {"name": "Dan", "class": "B", "score": 60},
    {"name": "Eva", "class": "A", "score": 79},
    {"name": "Fay", "class": "B", "score": 91},
]


def run_tests():
    print("Testing sort_by_score()...")
    print("-" * 40)

    tests = [
        ("6 students", STUDENTS, ["Cal", "Fay", "Amy", "Eva", "Ben", "Dan"]),
        ("first 3", STUDENTS[:3], ["Cal", "Amy", "Ben"]),
        ("ties keep order", [{"name": "P", "class": "A", "score": 70},
                             {"name": "Q", "class": "A", "score": 80},
                             {"name": "R", "class": "A", "score": 70}], ["Q", "P", "R"]),
        ("nobody", [], []),
    ]

    all_passed = True
    for i, (label, students, expected) in enumerate(tests, 1):
        result = sort_by_score(list(students))
        if result == expected:
            print(f"Test {i}: PASSED  {label} -> {result}")
        else:
            print(f"Test {i}: FAILED  {label} -> {result} (expected {expected})")
            all_passed = False

    print("-" * 40)
    if all_passed:
        print("ALL TESTS PASSED! Great job!")
    else:
        print("Some tests failed. Keep trying!")
    return all_passed


if __name__ == "__main__":
    run_tests()
