# Your Python Learning Path

This guide shows you **where to start**, **what order to go in**, and
**how to know you're ready for the next part**.

There are three levels:

- **Level 1 - The Basics:** loops, `if`, lists, strings, 2D grids
- **Level 2 - Data Structures:** dictionaries, tables of data, classes,
  linked lists, recursion, trees, grids
- **Level 3 - Real Programs and Real Data:** programs people can use,
  and data from messy files

Each folder is one **stage**. Do the stages in order.

---

## The Map

```
LEVEL 1  (the basics)

  Lists -> Math -> Logic -> Patterns -> Games -> Arrays (2D) -> Strings
                                                                   |
LEVEL 2  (data structures)                                         v

  Data -> Dict -> Records -> Class -> Linked List -> Recursion -> Tree -> Grid -> Projects
                                                                                     |
LEVEL 3  (real programs, real data)                                                  v

  Programs -> Files
```

### Inside every stage

```
00a, 00b, 00c ...   warm-ups      Very Easy / Easy    get to know the new idea
01, 02, 03 ...      the real work Easy -> Medium      use it to solve problems
(Challenge!)        the last ones Hard                stretch your brain
Checkpoint          one special exercise              proves you're ready to move on
```

Every stage starts easy again, so don't worry when a new stage feels new!

---

## Level 1: The Basics

| Step | Stage | Folder | What you learn | Checkpoint |
|------|-------|--------|----------------|------------|
| 1 | Lists | `list_exercises` | `for` loops, walking through a list | `02_remove_duplicates.py` |
| 2 | Math | `math_exercises` | `%`, `//`, loops that count | `04_gcd.py` |
| 3 | Logic | `logic_exercises` | `if / elif / else`, `and`, `or` | `01_triangle_type.py` |
| 4 | Patterns | `pattern_exercises` | loops inside loops | `03_diamond.py` |
| 5 | Games | `game_exercises` | putting rules into code | `02_tic_tac_toe_winner.py` |
| 6 | Arrays | `array_exercises` | 2D lists: rows and columns | `06_fill_spiral.py` |
| 7 | Strings | `string_exercises` | letters, words, building new strings | `06_compress_string.py` |

**Coming back after a long break?** Warm up before Level 2: solve these three
again in a fresh copy of the file, without looking at your old answer:

- `array_exercises/06_fill_spiral.py`
- `game_exercises/02_tic_tac_toe_winner.py`
- `string_exercises/06_compress_string.py`

If all three feel OK, you're ready for Level 2!

---

## Level 2: Data Structures

Each stage needs the one before it. Here's why the order matters:

### Step 8 - Data (`data_exercises`)

**You learn:** to track things while you loop - the biggest, the second biggest,
a running total, the longest streak. Then you build your own sort and search.

**Why first:** you already know how to find the max. Everything here grows
from that one idea.

**Rule:** no `max()`, `sort()` or `sorted()` - you build them yourself!

**Checkpoint:** `05_binary_search.py`

### Step 9 - Dict (`dict_exercises`)

**You learn:** dictionaries (look things up by name) and sets.

**Why now:** in Data you searched with loops. A dictionary finds things
instantly. `04_two_sum.py` shows you how much faster that is.

**Checkpoint:** `06_group_anagrams.py`

### Step 10 - Records (`records_exercises`)

**You learn:** real data is a table: a **list of dictionaries**. You'll filter rows,
average by group, sort by a column, and build a report.

**Why now:** each row is a dictionary, so you need Dict first.

**Unlock:** from `02` on you may use `sorted()` and `max()` - you've earned them!

**Checkpoint:** `04_class_report.py`

### Step 11 - Class (`class_exercises`)

**You learn:** to make your own kinds of objects, then build a **Stack**
and a **Queue** and use them in a puzzle and a game.

**Why now:** the next two stages are built out of objects.

**Checkpoint:** `06_hot_potato.py`

### Step 12 - Linked List (`linkedlist_exercises`)

**You learn:** a chain of `Node` objects, each pointing to the next.

**Why now:** a `Node` is a class - that's why Class came first.

**Tip:** draw boxes and arrows on paper! Every linked list bug is easier to
see in a drawing.

**Checkpoint:** `05_reverse.py`

### Step 13 - Recursion (`recursion_exercises`)

**You learn:** functions that call themselves. The tests check that you really
use recursion - no sneaky loops!

**Why now:** the last exercise does linked lists the recursive way. That's the
bridge to trees.

**Checkpoint:** `05_linked_list_recursion.py`

### Step 14 - Tree (`tree_exercises`)

**You learn:** each node has a left and a right child. Binary search trees.
Walking a tree in different orders.

**Why now:** almost every tree function is recursive. Use `show_tree()` to see your tree!

**Checkpoint:** `05_bst_insert.py`

### Step 15 - Grid (`grid_exercises`)

**You learn:** to move around a map - neighbors, flood fill, counting islands,
and spreading out step by step.

**Why now:** flood fill is recursion (Step 13), and spreading step by step is
level order (Step 14) on a map. Together they get you ready for the maze.

**Checkpoint:** `05_fire_spreads.py`

### Step 16 - Projects (`project_exercises`)

Bigger problems that use everything:

| Project | Uses |
|---------|------|
| `01_grade_book.py` | Class + Dict + Records |
| `02_top_words.py` | Strings + Dict + `sorted()` |
| `03_maze.py` | Grid + Queue + a `seen` set |

Finish all three and you've completed Level 2!

---

## Level 3: Real Programs and Real Data

### Step 17 - Programs (`program_exercises`)

**You learn:** `input()`, `while` loops that run until the user says stop,
`random`, and `try / except` so bad typing doesn't crash your program.
You'll build games and an app.

**Why now:** until now, tests gave your code its data. Now a PERSON does -
and people type strange things!

**Bonus:** when all the tests pass, the program starts for real. Play it,
then show it to your family!

**Checkpoint:** `03_todo_list.py`

### Step 18 - Files (`file_exercises`)

**You learn:** to read and write files, read CSV tables, and do real data work:
clean messy data, join two tables, and write a report.

**Why now:** it uses everything from Records (tables), Dict (joining) and
Programs (`try / except` for messy values).

**Checkpoint:** `04_weather_report.py` - then finish with `05_report_pipeline.py`!

---

## The Secret: Find the Max, Again and Again

Look how one idea keeps coming back, each time with a new kind of data:

```
list_exercises/00a_find_max.py          a list
data_exercises/00a_max_and_position.py  a list + where it is
dict_exercises/02_top_scorer.py         a dictionary
records_exercises/00b_best_student.py   a table
linkedlist_exercises/00d_find_max.py    a linked list
recursion_exercises/03_find_max.py      a list, recursively
tree_exercises/00c_tree_max.py          a tree
grid_exercises/04_biggest_island.py     islands on a map
program_exercises/00b_add_until_done.py numbers a person types in
file_exercises/04_weather_report.py     real data from a file
```

When a new data structure feels hard, ask yourself:
**"How would I find the max in this?"** That's usually the first step to
understanding it.

---

## How to Do One Exercise

1. **Read the whole top part** - TASK, EXAMPLES and HINT.
2. **Solve one example by hand** on paper before you type anything.
3. **Write your code** where it says `# YOUR CODE HERE`.
4. **Run it.** If a test fails, read it carefully: what did you get, and what
   was expected?
5. **All passed?** Explain your solution out loud to someone (a grown-up, a
   friend, or a rubber duck). If you can explain it, you've really learned it.
6. **Tick it off** in the tracker at the bottom of this page.

Never change the code below `TEST CODE (DO NOT MODIFY)`.

---

## When You're Stuck

Go down this ladder one step at a time:

1. **Read the TASK and EXAMPLES again.** Slowly.
2. **Do the smallest example by hand.** What steps did *you* take? Those are
   your code.
3. **Add `print()`** inside your loop to see what's really happening.
4. **Draw it.** Boxes for list items, arrows for links, a tree for trees.
5. **Take a break.** Seriously - your brain keeps working while you rest.
6. **Ask for help** - but ask for a *question* or a hint, not the answer.

It's OK to skip a Hard exercise and come back to it later.
It's **not** OK to skip a **Checkpoint** - that's how you know you're ready.

---

## Good Habits

- **Short and often beats long and rare.** 3-4 exercises a week, 30-45 minutes
  at a time, is a great pace.
- **Warm-ups too easy?** Skip ahead to `01`. Warm-ups are there to help,
  not to slow you down.
- **Need a break from Level 2?** `program_exercises` 00a to 03 only need
  Level 1. Make a game, then come back!
- **The redo test:** one week after you finish a stage, make a copy of its
  checkpoint file, erase your code in the copy, and solve it again from
  scratch. If you can, you really own it!
- **Banned tools are on purpose.** When an exercise says "no `max()`", it's
  because building it yourself is the lesson.

---

## My Progress Tracker

Change `[ ]` to `[x]` when you're done!

### Level 1

- [ ] Lists - checkpoint `02_remove_duplicates.py`
- [ ] Math - checkpoint `04_gcd.py`
- [ ] Logic - checkpoint `01_triangle_type.py`
- [ ] Patterns - checkpoint `03_diamond.py`
- [ ] Games - checkpoint `02_tic_tac_toe_winner.py`
- [ ] Arrays - checkpoint `06_fill_spiral.py`
- [ ] Strings - checkpoint `06_compress_string.py`

### Level 2

| Stage | All done | Checkpoint | Redo test (1 week later) |
|-------|:--------:|------------|:------------------------:|
| Data | [ ] | `05_binary_search.py` | [ ] |
| Dict | [ ] | `06_group_anagrams.py` | [ ] |
| Records | [ ] | `04_class_report.py` | [ ] |
| Class | [ ] | `06_hot_potato.py` | [ ] |
| Linked List | [ ] | `05_reverse.py` | [ ] |
| Recursion | [ ] | `05_linked_list_recursion.py` | [ ] |
| Tree | [ ] | `05_bst_insert.py` | [ ] |
| Grid | [ ] | `05_fire_spreads.py` | [ ] |
| Projects | [ ] | all three projects | - |

### Level 3

| Stage | All done | Checkpoint | Redo test (1 week later) |
|-------|:--------:|------------|:------------------------:|
| Programs | [ ] | `03_todo_list.py` | [ ] |
| Files | [ ] | `04_weather_report.py` | [ ] |

---

## For Grown-ups

- **Help with questions, not answers:** "What did you expect to happen? What
  happened instead?" "Show me on paper." "What would you do by hand?"
- **Don't type for them.** Even fixing one line takes away the "I did it!" moment.
- **Slow down if** tests pass by trial and error but they can't explain the code.
- **Speed up if** warm-ups take a few minutes each - skip straight to `01`.
- **Checkpoints are the real signal.** The redo test a week later tells you more
  than the number of exercises finished.
