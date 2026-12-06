r"""
=== Exercise 02: Clean Up Messy Data ===

REAL DATA IS MESSY!
Open data/messy_students.csv. People typed it in a hurry:

    name,class,score
      amy ,a,88           <- extra spaces, small letters
    Ben,B, 72
    cal,A,95
    Dan,b,                <- no score!
    EVA,A,79              <- SHOUTING
    ...
    ben,b,72              <- Ben typed in twice!
    Gus,C,n/a             <- "n/a" is not a score
    ,A,50                 <- no name!

Real data scientists say they spend most of their time CLEANING data.
Now it's your turn!

TASK:
Take the rows (from read_csv - every value is text) and return a NEW list
of clean rows. For each row:
    name   ->  strip the spaces, then make it Title Case    "  amy " -> "Amy"
    class  ->  strip the spaces, then make it UPPERCASE      " b "   -> "B"
    score  ->  turn it into a number with to_number()        " 72"   -> 72
Then THROW AWAY the row if:
    - the name is empty, or
    - the score is None (missing or not a number), or
    - a row with the same name AND class was already kept (a duplicate)

EXAMPLE:
clean_rows(read_csv(data_file("messy_students.csv")))  ->
    [
        {"name": "Amy", "class": "A", "score": 88},
        {"name": "Ben", "class": "B", "score": 72},
        {"name": "Cal", "class": "A", "score": 95},
        {"name": "Eva", "class": "A", "score": 79},
        {"name": "Fay", "class": "B", "score": 91.5},
        {"name": "Ivy", "class": "B", "score": 80},
        {"name": "Hal", "class": "C", "score": 64},
    ]

HINT:
- "  aMY ".strip().title()  ->  "Amy"
- To spot duplicates, keep a SET of (name, class) tuples you've already kept.
- read_csv() and to_number() are ready below - you built them already!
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
    """
    Clean up messy student rows.

    Args:
        rows: a list of dictionaries with "name", "class" and "score" (all text)
    Returns:
        A new list of clean dictionaries (score is a number)
    """
    # YOUR CODE HERE
    clean = []

    return clean


# ============ TEST CODE (DO NOT MODIFY) ============
def row(name, cls, score):
    return {"name": name, "class": cls, "score": score}


def run_tests():
    print("Testing clean_rows()...")
    print("-" * 40)

    tests = [
        ("messy_students.csv", None, [
            row("Amy", "A", 88), row("Ben", "B", 72), row("Cal", "A", 95),
            row("Eva", "A", 79), row("Fay", "B", 91.5), row("Ivy", "B", 80),
            row("Hal", "C", 64),
        ]),
        ("already clean", [row("Amy", "A", "88")], [row("Amy", "A", 88)]),
        ("tidy up the text", [row("  mary ann ", " c ", " 70 ")], [row("Mary Ann", "C", 70)]),
        ("missing and bad scores", [row("Ann", "A", ""), row("Bob", "A", "n/a"),
                                    row("Cy", "A", "0")], [row("Cy", "A", 0)]),
        ("no name", [row("", "A", "50"), row("   ", "B", "60")], []),
        ("duplicates", [row("Zoe", "A", "90"), row("zoe", "a", "85"), row("Zoe", "B", "70")],
         [row("Zoe", "A", 90), row("Zoe", "B", 70)]),
        ("empty table", [], []),
    ]

    all_passed = True
    for i, (label, rows, expected) in enumerate(tests, 1):
        try:
            if rows is None:
                rows = read_csv(data_file("messy_students.csv"))
            result = clean_rows(rows)
        except Exception as e:
            result = f"ERROR: {type(e).__name__}: {e}"
        if result == expected:
            print(f"Test {i}: PASSED  {label} -> {len(result)} clean rows")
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
