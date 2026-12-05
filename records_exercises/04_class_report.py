"""
=== Exercise 04: Class Report (Challenge!) ===

TASK:
Make a REPORT for every class. For each class, work out:
    "count"    ->  how many students are in it
    "average"  ->  the average score, rounded to 1 decimal place
    "best"     ->  the name of the student with the highest score
                   (if there is a tie, the one who comes first)

Return a dictionary of dictionaries:  class -> its report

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
(the students above)  ->
{
    "A": {"count": 3, "average": 87.3, "best": "Cal"},
    "B": {"count": 3, "average": 74.3, "best": "Fay"},
}

This exercise puts together everything from this section!

HINT:
- Step 1: GROUP the students by class (like dict_exercises/01_group_by_first_letter.py)
      by_class = {"A": [Amy's dict, Cal's dict, Eva's dict], "B": [...]}
- Step 2: for each class and its list of students, build its report:
      count   ->  len(...)
      average ->  add up the scores, divide, round
      best    ->  max(..., key=...) or your own find_max loop
- Breaking a big problem into small steps is what real programmers do!
"""


def class_report(students):
    """
    Build a report for each class.

    Args:
        students: a list of student dictionaries
    Returns:
        A dictionary of class -> {"count": ..., "average": ..., "best": ...}
    """
    # YOUR CODE HERE
    report = {}

    return report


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
    print("Testing class_report()...")
    print("-" * 40)

    more = STUDENTS + [
        {"name": "Gus", "class": "C", "score": 85},
        {"name": "Hal", "class": "B", "score": 91},
    ]

    tests = [
        ("6 students", STUDENTS, {
            "A": {"count": 3, "average": 87.3, "best": "Cal"},
            "B": {"count": 3, "average": 74.3, "best": "Fay"},
        }),
        ("3 classes, with a tie", more, {
            "A": {"count": 3, "average": 87.3, "best": "Cal"},
            "B": {"count": 4, "average": 78.5, "best": "Fay"},
            "C": {"count": 1, "average": 85.0, "best": "Gus"},
        }),
        ("nobody", [], {}),
    ]

    all_passed = True
    for i, (label, students, expected) in enumerate(tests, 1):
        result = class_report(students)
        if result == expected:
            print(f"Test {i}: PASSED  {label}")
            for c in result:
                print(f"           {c}: {result[c]}")
        else:
            print(f"Test {i}: FAILED  {label}")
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
