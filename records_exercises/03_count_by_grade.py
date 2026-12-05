"""
=== Exercise 03: How Many of Each Grade? ===

TASK:
Turn each score into a letter grade, then COUNT how many students got each grade.

    90 and up  ->  "A"
    80 - 89    ->  "B"
    70 - 79    ->  "C"
    60 - 69    ->  "D"
    below 60   ->  "F"

Return a dictionary with ALL FIVE grades, even if the count is 0:
    {"A": ?, "B": ?, "C": ?, "D": ?, "F": ?}

EXAMPLE DATA:
students = [
    {"name": "Amy", "class": "A", "score": 88},   # B
    {"name": "Ben", "class": "B", "score": 72},   # C
    {"name": "Cal", "class": "A", "score": 95},   # A
]

EXAMPLE:
(the students above)  ->  {"A": 1, "B": 1, "C": 1, "D": 0, "F": 0}

HINT:
- You did score -> grade before in logic_exercises/00b_grade_level.py!
  Write a small helper function `to_grade(score)` here.
- Start with all five grades set to 0:
      counts = {"A": 0, "B": 0, "C": 0, "D": 0, "F": 0}
- For each student: find the grade, then add 1 to that grade's count
"""


def count_by_grade(students):
    """
    Count how many students got each letter grade.

    Args:
        students: a list of student dictionaries
    Returns:
        A dictionary with keys "A", "B", "C", "D", "F" and their counts
    """
    # YOUR CODE HERE
    counts = {}

    return counts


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
    print("Testing count_by_grade()...")
    print("-" * 40)

    edge = [{"name": n, "class": "A", "score": s}
            for n, s in [("a", 90), ("b", 89), ("c", 80), ("d", 70), ("e", 69), ("f", 59), ("g", 0)]]

    tests = [
        ("6 students", STUDENTS, {"A": 2, "B": 1, "C": 2, "D": 1, "F": 0}),
        ("first 3", STUDENTS[:3], {"A": 1, "B": 1, "C": 1, "D": 0, "F": 0}),
        ("edge scores", edge, {"A": 1, "B": 2, "C": 1, "D": 1, "F": 2}),
        ("nobody", [], {"A": 0, "B": 0, "C": 0, "D": 0, "F": 0}),
    ]

    all_passed = True
    for i, (label, students, expected) in enumerate(tests, 1):
        result = count_by_grade(students)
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
