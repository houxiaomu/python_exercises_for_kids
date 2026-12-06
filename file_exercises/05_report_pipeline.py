r"""
=== Exercise 05: The Full Pipeline (Challenge!) ===

TASK:
Do a real data job from start to finish - just like a data scientist:

    messy_students.csv --read--> --clean--> --join teachers--> --group by class-->
        --summarize--> --write--> report.txt

make_report(students_file, teachers_file, out_file) should:
    1. READ   the students file and CLEAN the rows    (read_csv, clean_rows)
    2. READ   the teachers file                       (read_csv)
    3. GROUP  the students by class
    4. For each class, in ALPHABETICAL order, make one line like this:
           Class A (Ms Lee) - students: 3, average: 87.3, best: Cal
       - the teacher is "Unknown" if the class isn't in the teachers file
       - the average is rounded to 1 decimal place
       - best is the student with the highest score (the first one if there's a tie)
    5. WRITE  the lines into out_file, one per line   (like file_exercises/00b)
    6. RETURN the list of lines

EXAMPLE:
make_report(data_file("messy_students.csv"), data_file("teachers.csv"), "report.txt")
    ->  [
            "Class A (Ms Lee) - students: 3, average: 87.3, best: Cal",
            "Class B (Mr Khan) - students: 3, average: 81.2, best: Fay",
            "Class C (Unknown) - students: 1, average: 64.0, best: Hal",
        ]
    and report.txt has those 3 lines in it.

HINT:
- read_csv, to_number and clean_rows are ready below. You built them all!
- Grouping is just like dict_exercises/01_group_by_first_letter.py:
      by_class = {"A": [Amy's row, Cal's row, Eva's row], "B": [...], ...}
- sorted(by_class) gives you the class names in alphabetical order.
- Break it into small steps. Print things as you go to check each step!

When this works, look at what you made: a program that turns a messy file
into a clean report. That's real data work!
"""

import os

HERE = os.path.dirname(os.path.abspath(__file__))


def data_file(name):
    """The full path of a file in the data folder. You don't need to change this."""
    return os.path.join(HERE, "data", name)


def read_csv(filename):
    """Read a CSV file into a list of dictionaries. You don't need to change this."""
    lines = []
    with open(filename) as f:
        for line in f:
            if line.strip() != "":
                lines.append(line.strip())
    header = lines[0].split(",")
    rows = []
    for line in lines[1:]:
        values = line.split(",")
        row = {}
        for i in range(len(header)):
            row[header[i]] = values[i]
        rows.append(row)
    return rows


def to_number(text):
    """Turn text into an int or float, or None. You don't need to change this."""
    text = text.strip()
    try:
        return int(text)
    except ValueError:
        pass
    try:
        return float(text)
    except ValueError:
        return None


def clean_rows(rows):
    """Clean up messy student rows. You don't need to change this."""
    clean = []
    kept = set()
    for row in rows:
        name = row["name"].strip().title()
        cls = row["class"].strip().upper()
        score = to_number(row["score"])
        if name == "" or score is None or (name, cls) in kept:
            continue
        kept.add((name, cls))
        clean.append({"name": name, "class": cls, "score": score})
    return clean


def make_report(students_file, teachers_file, out_file):
    """
    Turn a messy students file into a clean class report.

    Args:
        students_file: the path of the students CSV file
        teachers_file: the path of the teachers CSV file
        out_file: the path of the report file to write
    Returns:
        The list of report lines
    """
    # YOUR CODE HERE
    lines = []

    return lines


# ============ TEST CODE (DO NOT MODIFY) ============
import tempfile


def run_tests():
    print("Testing make_report()...")
    print("-" * 40)

    folder = tempfile.TemporaryDirectory()

    def make(name, text):
        path = os.path.join(folder.name, name)
        with open(path, "w") as f:
            f.write(text)
        return path

    no_teachers = make("no_teachers.csv", "class,teacher\n")
    tests = [
        ("messy_students.csv", data_file("messy_students.csv"), data_file("teachers.csv"), [
            "Class A (Ms Lee) - students: 3, average: 87.3, best: Cal",
            "Class B (Mr Khan) - students: 3, average: 81.2, best: Fay",
            "Class C (Unknown) - students: 1, average: 64.0, best: Hal",
        ]),
        ("clean students.csv", data_file("students.csv"), data_file("teachers.csv"), [
            "Class A (Ms Lee) - students: 3, average: 87.3, best: Cal",
            "Class B (Mr Khan) - students: 3, average: 74.3, best: Fay",
        ]),
        ("classes in alphabetical order, a tie for best",
         make("s1.csv", "name,class,score\nZed,Z,70\nAmy,M,80\nBo,M,80\nCy,B,50\n"), no_teachers, [
             "Class B (Unknown) - students: 1, average: 50.0, best: Cy",
             "Class M (Unknown) - students: 2, average: 80.0, best: Amy",
             "Class Z (Unknown) - students: 1, average: 70.0, best: Zed",
         ]),
        ("everything gets cleaned away",
         make("s2.csv", "name,class,score\n,A,50\nBob,A,n/a\n"), no_teachers, []),
    ]

    all_passed = True
    for i, (label, students_file, teachers_file, expected) in enumerate(tests, 1):
        out_file = os.path.join(folder.name, f"report{i}.txt")
        problem = None
        try:
            result = make_report(students_file, teachers_file, out_file)
            if result == expected:
                if not os.path.exists(out_file):
                    problem = "the report file was not written"
                else:
                    with open(out_file) as f:
                        written = f.read().splitlines()
                    if written != expected:
                        problem = f"the report file has {written}"
        except Exception as e:
            result = f"ERROR: {type(e).__name__}: {e}"
        if result == expected and problem is None:
            print(f"Test {i}: PASSED  {label}")
        else:
            print(f"Test {i}: FAILED  {label}")
            if problem:
                print(f"         Problem: {problem}")
            print(f"         got      {result}")
            print(f"         expected {expected}")
            all_passed = False

    folder.cleanup()
    print("-" * 40)
    if all_passed:
        print("ALL TESTS PASSED! Great job!")
        print("You turned a messy file into a clean report. That's real data work!")
    else:
        print("Some tests failed. Keep trying!")
    return all_passed


if __name__ == "__main__":
    run_tests()
