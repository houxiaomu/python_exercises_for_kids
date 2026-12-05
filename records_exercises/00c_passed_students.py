"""
=== Exercise 0c: Who Passed? ===

TASK:
Return the NAMES of all students whose score is AT LEAST `pass_mark`.
Keep them in the same order as the table.

This is called FILTERING: keep the rows you want, skip the rest.

EXAMPLE DATA:
students = [
    {"name": "Amy", "class": "A", "score": 88},
    {"name": "Ben", "class": "B", "score": 72},
    {"name": "Cal", "class": "A", "score": 95},
    {"name": "Dan", "class": "B", "score": 60},
]

EXAMPLES:
pass_mark 80   ->  ["Amy", "Cal"]
pass_mark 72   ->  ["Amy", "Ben", "Cal"]     (72 is AT LEAST 72, so Ben passes)
pass_mark 100  ->  []

HINT:
- Loop over the students
- Use >= to check the score
- Append the NAME (not the whole dictionary!) to your result
"""


def passed_students(students, pass_mark):
    """
    Find the names of students who passed.

    Args:
        students: a list of student dictionaries
        pass_mark: the lowest score that passes
    Returns:
        A list of names of students who passed
    """
    # YOUR CODE HERE
    passed = []

    return passed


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
    print("Testing passed_students()...")
    print("-" * 40)

    tests = [
        (80, STUDENTS, ["Amy", "Cal", "Fay"]),
        (72, STUDENTS, ["Amy", "Ben", "Cal", "Eva", "Fay"]),
        (60, STUDENTS, ["Amy", "Ben", "Cal", "Dan", "Eva", "Fay"]),
        (100, STUDENTS, []),
        (90, STUDENTS, ["Cal", "Fay"]),
        (50, [], []),
    ]

    all_passed = True
    for i, (pass_mark, students, expected) in enumerate(tests, 1):
        result = passed_students(students, pass_mark)
        if result == expected:
            print(f"Test {i}: PASSED  pass mark {pass_mark} -> {result}")
        else:
            print(f"Test {i}: FAILED  pass mark {pass_mark} -> {result} (expected {expected})")
            all_passed = False

    print("-" * 40)
    if all_passed:
        print("ALL TESTS PASSED! Great job!")
    else:
        print("Some tests failed. Keep trying!")
    return all_passed


if __name__ == "__main__":
    run_tests()
