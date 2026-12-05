"""
=== Exercise 0b: Best Student ===

TASK:
Find the student with the HIGHEST score and return their NAME.
If two students tie, return the one who comes first.
If there are no students, return None.

EXAMPLE DATA:
students = [
    {"name": "Amy", "class": "A", "score": 88},
    {"name": "Ben", "class": "B", "score": 72},
    {"name": "Cal", "class": "A", "score": 95},
]

EXAMPLES:
(the 3 students above)  ->  "Cal"
[]                      ->  None

find_max ONE MORE TIME!
List of numbers  ->  you remembered the biggest number
Dictionary       ->  you remembered the best score AND the name
Table            ->  remember the best STUDENT (the whole row!)

HINT:
- Keep `best` = the best student dictionary so far (start with None)
- For each student:
      if best is None or student["score"] > best["score"]:
          best = student
- At the end, return best["name"]  (careful if best is still None!)
"""


def best_student(students):
    """
    Find the name of the student with the highest score.

    Args:
        students: a list of student dictionaries
    Returns:
        The best student's name, or None if the list is empty
    """
    # YOUR CODE HERE
    best = None

    return None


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
    print("Testing best_student()...")
    print("-" * 40)

    tests = [
        ("6 students", STUDENTS, "Cal"),
        ("first 2", STUDENTS[:2], "Amy"),
        ("class B only", [s for s in STUDENTS if s["class"] == "B"], "Fay"),
        ("a tie", [{"name": "Kim", "class": "A", "score": 90},
                   {"name": "Lee", "class": "A", "score": 90}], "Kim"),
        ("nobody", [], None),
    ]

    all_passed = True
    for i, (label, students, expected) in enumerate(tests, 1):
        result = best_student(students)
        if result == expected:
            print(f"Test {i}: PASSED  {label} -> {result!r}")
        else:
            print(f"Test {i}: FAILED  {label} -> {result!r} (expected {expected!r})")
            all_passed = False

    print("-" * 40)
    if all_passed:
        print("ALL TESTS PASSED! Great job!")
    else:
        print("Some tests failed. Keep trying!")
    return all_passed


if __name__ == "__main__":
    run_tests()
