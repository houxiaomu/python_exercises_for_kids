"""
=== Exercise 0a: Get All Names ===

REAL DATA LOOKS LIKE THIS:
Most real data is a TABLE. In Python we store a table as a
LIST of DICTIONARIES - one dictionary for each row:

    name  | class | score            students = [
    ------+-------+------                {"name": "Amy", "class": "A", "score": 88},
    Amy   |   A   |  88                  {"name": "Ben", "class": "B", "score": 72},
    Ben   |   B   |  72                  {"name": "Cal", "class": "A", "score": 95},
    Cal   |   A   |  95              ]

    students[0]            ->  {"name": "Amy", "class": "A", "score": 88}
    students[0]["name"]    ->  "Amy"
    students[2]["score"]   ->  95

TASK:
Return a list of all the students' NAMES, in order.

EXAMPLES:
(the 3 students above)  ->  ["Amy", "Ben", "Cal"]
[]                      ->  []

HINT:
- for student in students:
      student is ONE dictionary (one row)
      student["name"] is that student's name
"""


def get_names(students):
    """
    Get the name of every student.

    Args:
        students: a list of student dictionaries
    Returns:
        A list of names
    """
    # YOUR CODE HERE
    names = []

    return names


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
    print("Testing get_names()...")
    print("-" * 40)

    tests = [
        ("6 students", STUDENTS, ["Amy", "Ben", "Cal", "Dan", "Eva", "Fay"]),
        ("first 3", STUDENTS[:3], ["Amy", "Ben", "Cal"]),
        ("1 student", [{"name": "Zed", "class": "C", "score": 50}], ["Zed"]),
        ("nobody", [], []),
    ]

    all_passed = True
    for i, (label, students, expected) in enumerate(tests, 1):
        result = get_names(students)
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
