r"""
=== Exercise 04: Weather Report ===

TASK:
data/weather.csv has the temperature for 10 summer days.
But the thermometer broke a couple of times:

    date,temp
    2026-07-01,22
    2026-07-02,25
    2026-07-03,             <- missing!
    2026-07-04,19
    ...
    2026-07-08,n/a          <- missing!
    ...

Read the file and return a REPORT dictionary:
    "days"         how many days HAVE a temperature
    "missing"      how many days DON'T
    "average"      the average temperature, rounded to 1 decimal place
    "hottest"      the DATE of the hottest day   (if there's a tie, the first one)
    "coldest"      the DATE of the coldest day   (if there's a tie, the first one)
    "warm_streak"  the most days IN A ROW that were 20 degrees or more
                   (a missing day breaks the streak - we don't know if it was warm!)

EXAMPLE:
weather_report(data_file("weather.csv"))  ->
    {"days": 8, "missing": 2, "average": 22.5,
     "hottest": "2026-07-07", "coldest": "2026-07-10", "warm_streak": 3}

If NO day has a temperature, use None for average, hottest and coldest,
and 0 for warm_streak.

YOU'VE DONE ALL OF THIS BEFORE!
    hottest / coldest   ->  find the max (and its position) - data_exercises/00a
    warm_streak         ->  longest streak                  - data_exercises/01
    missing values      ->  to_number gives None            - file_exercises/01
Now it's all in one function, on real data from a file.

HINT:
read_csv() and to_number() are ready below. Do ONE loop over the rows and
keep track of everything at once - or several simple loops. Both are fine!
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


def weather_report(filename):
    """
    Summarize a weather file.

    Args:
        filename: the path of a CSV file with "date" and "temp" columns
    Returns:
        A dictionary with days, missing, average, hottest, coldest and warm_streak
    """
    # YOUR CODE HERE
    report = {}

    return report


# ============ TEST CODE (DO NOT MODIFY) ============
import tempfile


def run_tests():
    print("Testing weather_report()...")
    print("-" * 40)

    folder = tempfile.TemporaryDirectory()

    def make(name, rows):
        path = os.path.join(folder.name, name)
        with open(path, "w") as f:
            f.write("date,temp\n")
            for date, temp in rows:
                f.write(f"{date},{temp}\n")
        return path

    def rep(days, missing, average, hottest, coldest, warm_streak):
        return {"days": days, "missing": missing, "average": average,
                "hottest": hottest, "coldest": coldest, "warm_streak": warm_streak}

    tests = [
        ("weather.csv", data_file("weather.csv"),
         rep(8, 2, 22.5, "2026-07-07", "2026-07-10", 3)),
        ("ties go to the first day", make("ties.csv", [("mon", "30"), ("tue", "30"), ("wed", "10")]),
         rep(3, 0, 23.3, "mon", "wed", 2)),
        ("a cold week", make("cold.csv", [("d1", "5"), ("d2", "-2"), ("d3", "8")]),
         rep(3, 0, 3.7, "d3", "d2", 0)),
        ("warm all the way", make("warm.csv", [("a", "20"), ("b", "21"), ("c", "25"), ("d", "20")]),
         rep(4, 0, 21.5, "c", "a", 4)),
        ("a missing day breaks the streak", make("gap.csv", [("a", "25"), ("b", "26"), ("c", ""),
                                                             ("d", "27"), ("e", "28"), ("f", "29")]),
         rep(5, 1, 27.0, "f", "a", 3)),
        ("thermometer always broken", make("broken.csv", [("a", ""), ("b", "n/a")]),
         rep(0, 2, None, None, None, 0)),
    ]

    all_passed = True
    for i, (label, filename, expected) in enumerate(tests, 1):
        try:
            result = weather_report(filename)
        except Exception as e:
            result = f"ERROR: {type(e).__name__}: {e}"
        if result == expected:
            print(f"Test {i}: PASSED  {label}")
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
