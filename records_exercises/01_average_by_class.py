"""
=== Exercise 01: Average Score for Each Class ===

TASK:
Work out the AVERAGE score of each class.
Return a dictionary: class -> average score, rounded to 1 decimal place.

EXAMPLE DATA:
students = [
    {"name": "Amy", "class": "A", "score": 88},
    {"name": "Ben", "class": "B", "score": 72},
    {"name": "Cal", "class": "A", "score": 95},
    {"name": "Dan", "class": "B", "score": 60},
    {"name": "Eva", "class": "A", "score": 79},
    {"name": "Fay", "class": "B", "score": 91},
]

EXAMPLE:
(the students above)  ->  {"A": 87.3, "B": 74.3}

    Class A: (88 + 95 + 79) / 3 = 87.333...  ->  87.3
    Class B: (72 + 60 + 91) / 3 = 74.333...  ->  74.3

[]  ->  {}

HINT:
- Use TWO dictionaries while you loop:
      totals = {}   # class -> total of scores
      counts = {}   # class -> how many students
- After the loop, go through each class and work out
      totals[c] / counts[c]
- round(87.3333, 1)  ->  87.3
"""


def average_by_class(students):
    """
    Work out the average score of each class.

    Args:
        students: a list of student dictionaries
    Returns:
        A dictionary of class -> average score (rounded to 1 decimal)
    """
    # YOUR CODE HERE
    averages = {}

    return averages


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
    print("Testing average_by_class()...")
    print("-" * 40)

    tests = [
        ("6 students", STUDENTS, {"A": 87.3, "B": 74.3}),
        ("first 2", STUDENTS[:2], {"A": 88.0, "B": 72.0}),
        ("one class", [{"name": "X", "class": "C", "score": 70},
                       {"name": "Y", "class": "C", "score": 75}], {"C": 72.5}),
        ("nobody", [], {}),
    ]

    all_passed = True
    for i, (label, students, expected) in enumerate(tests, 1):
        result = average_by_class(students)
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
