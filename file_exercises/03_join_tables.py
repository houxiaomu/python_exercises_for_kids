r"""
=== Exercise 03: Join Two Tables ===

TASK:
Real data is often split into SEVERAL tables. We have:

    students                                teachers
    name  class  score                      class  teacher
    Amy   A      88                         A      Ms Lee
    Ben   B      72                         B      Mr Khan
    Hal   C      64

Put them together: return a NEW list of student rows, each with an extra
"teacher" key. If a class has no teacher in the table, use "Unknown".

EXAMPLE:
join_tables(students, teachers)  ->
    [
        {"name": "Amy", "class": "A", "score": 88, "teacher": "Ms Lee"},
        {"name": "Ben", "class": "B", "score": 72, "teacher": "Mr Khan"},
        {"name": "Hal", "class": "C", "score": 64, "teacher": "Unknown"},
    ]

Don't change the original student rows - make new ones!
    new_row = dict(old_row)       # a copy
    new_row["teacher"] = ...

THE SMART WAY:
For each student, you COULD loop through every teacher row to find the
right class. But remember dict_exercises/04_two_sum.py? A dictionary is
much faster. Build one FIRST:
    teacher_of = {"A": "Ms Lee", "B": "Mr Khan"}
Then each student needs just one lookup:  teacher_of.get(..., "Unknown")

Joining tables like this is one of the most important tricks in data work.
Databases do it all day long!
"""


def join_tables(students, teachers):
    """
    Add each student's teacher.

    Args:
        students: a list of dictionaries with "name", "class" and "score"
        teachers: a list of dictionaries with "class" and "teacher"
    Returns:
        A new list of student dictionaries, each with a "teacher" key added
    """
    # YOUR CODE HERE
    joined = []

    return joined


# ============ TEST CODE (DO NOT MODIFY) ============
def run_tests():
    print("Testing join_tables()...")
    print("-" * 40)

    def s(name, cls, score):
        return {"name": name, "class": cls, "score": score}

    def t(cls, teacher):
        return {"class": cls, "teacher": teacher}

    def j(name, cls, score, teacher):
        return {"name": name, "class": cls, "score": score, "teacher": teacher}

    teachers = [t("A", "Ms Lee"), t("B", "Mr Khan")]
    tests = [
        ("example", [s("Amy", "A", 88), s("Ben", "B", 72), s("Hal", "C", 64)], teachers,
         [j("Amy", "A", 88, "Ms Lee"), j("Ben", "B", 72, "Mr Khan"), j("Hal", "C", 64, "Unknown")]),
        ("many in one class", [s("Cal", "A", 95), s("Eva", "A", 79)], teachers,
         [j("Cal", "A", 95, "Ms Lee"), j("Eva", "A", 79, "Ms Lee")]),
        ("no teachers at all", [s("Amy", "A", 88)], [],
         [j("Amy", "A", 88, "Unknown")]),
        ("no students", [], teachers, []),
        ("extra teachers are fine", [s("Ben", "B", 72)],
         teachers + [t("C", "Dr Ng"), t("D", "Mrs Ruiz")],
         [j("Ben", "B", 72, "Mr Khan")]),
    ]

    all_passed = True
    for i, (label, students, teacher_rows, expected) in enumerate(tests, 1):
        before = [dict(r) for r in students]
        try:
            result = join_tables(students, teacher_rows)
            if result == expected and students != before:
                result = "you changed the original student rows - make copies!"
        except Exception as e:
            result = f"ERROR: {type(e).__name__}: {e}"
        if result == expected:
            print(f"Test {i}: PASSED  {label}")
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
