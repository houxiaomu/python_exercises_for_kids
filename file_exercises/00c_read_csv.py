r"""
=== Exercise 0c: Read a Table (CSV File) ===

WHAT IS A CSV FILE?
CSV means "Comma-Separated Values". It's the most common way to save a
table. Open data/students.csv:

    name,class,score          <- the HEADER: the column names
    Amy,A,88                  <- one row per line
    Ben,B,72
    ...

Spreadsheet apps can open and save CSV files too!

TASK:
Read a CSV file into a LIST OF DICTIONARIES - just like the tables in
records_exercises! Use the header for the keys. Skip empty lines.

EXAMPLE:
read_csv(data_file("students.csv"))  ->
    [
        {"name": "Amy", "class": "A", "score": "88"},
        {"name": "Ben", "class": "B", "score": "72"},
        ...
    ]

NOTICE: "88" is TEXT, not a number! Everything in a file is text.
(Turning it into numbers is the next exercise.)

HINT:
- "Amy,A,88".split(",")  ->  ["Amy", "A", "88"]
- Read the lines (like 0a), then:
      header = the first line, split by commas  ->  ["name", "class", "score"]
      for each other line:
          values = the line, split by commas
          row = {}
          for i in range(len(header)):
              row[header[i]] = values[i]
- Only strip the WHOLE line (to remove "\n"). Don't strip each value -
  cleaning up the values is a job for later.
"""

import os

HERE = os.path.dirname(os.path.abspath(__file__))


def data_file(name):
    """The full path of a file in the data folder. You don't need to change this."""
    return os.path.join(HERE, "data", name)


def read_csv(filename):
    """
    Read a CSV file into a list of dictionaries.

    Args:
        filename: the path of the CSV file
    Returns:
        A list with one dictionary per row (all values are strings)
    """
    # YOUR CODE HERE
    rows = []

    return rows


# ============ TEST CODE (DO NOT MODIFY) ============
import tempfile


def run_tests():
    print("Testing read_csv()...")
    print("-" * 40)

    folder = tempfile.TemporaryDirectory()

    def make(name, text):
        path = os.path.join(folder.name, name)
        with open(path, "w") as f:
            f.write(text)
        return path

    tests = [
        ("students.csv", data_file("students.csv"), [
            {"name": "Amy", "class": "A", "score": "88"},
            {"name": "Ben", "class": "B", "score": "72"},
            {"name": "Cal", "class": "A", "score": "95"},
            {"name": "Dan", "class": "B", "score": "60"},
            {"name": "Eva", "class": "A", "score": "79"},
            {"name": "Fay", "class": "B", "score": "91"},
        ]),
        ("teachers.csv", data_file("teachers.csv"), [
            {"class": "A", "teacher": "Ms Lee"},
            {"class": "B", "teacher": "Mr Khan"},
        ]),
        ("empty lines are skipped", make("gaps.csv", "a,b\n1,2\n\n3,4\n\n"), [
            {"a": "1", "b": "2"},
            {"a": "3", "b": "4"},
        ]),
        ("only a header", make("header.csv", "x,y,z\n"), []),
        ("empty values stay empty", make("holes.csv", "pet,age\ncat,\n,5\n"), [
            {"pet": "cat", "age": ""},
            {"pet": "", "age": "5"},
        ]),
    ]

    all_passed = True
    for i, (label, filename, expected) in enumerate(tests, 1):
        try:
            result = read_csv(filename)
        except Exception as e:
            result = f"ERROR: {type(e).__name__}: {e}"
        if result == expected:
            print(f"Test {i}: PASSED  {label} -> {len(result)} rows")
        else:
            print(f"Test {i}: FAILED  {label}")
            print(f"         got      {result}")
            print(f"         expected {expected}")
            all_passed = False

    folder.cleanup()
    print("-" * 40)
    if all_passed:
        print("ALL TESTS PASSED! Great job!")
    else:
        print("Some tests failed. Keep trying!")
    return all_passed


if __name__ == "__main__":
    run_tests()
