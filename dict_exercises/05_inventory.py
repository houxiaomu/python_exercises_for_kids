"""
=== Exercise 05: Shop Inventory ===

TASK:
You run a small shop. The inventory is a dictionary: item -> how many you have.
You get a list of ACTIONS. Each action is a tuple: (what, item, amount)

    ("add",  "apple", 5)   ->  5 more apples arrive
    ("sell", "apple", 2)   ->  sell 2 apples

Rules:
1. "add" an item you don't have yet  ->  it becomes a new key
2. "sell" MORE than you have         ->  do nothing (can't sell what you don't have!)
3. "sell" an item you don't have     ->  do nothing
4. If an item drops to 0             ->  REMOVE it from the dictionary

Change the inventory and return it.

EXAMPLE:
inventory = {"apple": 3}
actions = [("add", "apple", 5),    # apple: 8
           ("add", "pear", 2),     # pear: 2 (new!)
           ("sell", "apple", 1),   # apple: 7
           ("sell", "pear", 9),    # not enough pears - nothing happens
           ("sell", "pear", 2)]    # pear: 0 - remove it!
result  ->  {"apple": 7}

HINT:
- Loop:  for what, item, amount in actions:
- Use if / elif to check what == "add" or what == "sell"
- To remove a key:  del inventory[item]
- Check rules 2 and 3 BEFORE you subtract
"""


def update_inventory(inventory, actions):
    """
    Apply add/sell actions to the inventory.

    Args:
        inventory: a dictionary of item -> count
        actions: a list of (what, item, amount) tuples
    Returns:
        The updated inventory dictionary
    """
    # YOUR CODE HERE

    return inventory


# ============ TEST CODE (DO NOT MODIFY) ============
def run_tests():
    print("Testing update_inventory()...")
    print("-" * 40)

    tests = [
        ("example from the top",
         {"apple": 3},
         [("add", "apple", 5), ("add", "pear", 2), ("sell", "apple", 1),
          ("sell", "pear", 9), ("sell", "pear", 2)],
         {"apple": 7}),
        ("add a new item", {}, [("add", "milk", 4)], {"milk": 4}),
        ("sell some", {"egg": 12}, [("sell", "egg", 5)], {"egg": 7}),
        ("sell too many", {"egg": 2}, [("sell", "egg", 3)], {"egg": 2}),
        ("sell what you don't have", {"egg": 2}, [("sell", "ham", 1)], {"egg": 2}),
        ("sell out", {"egg": 2}, [("sell", "egg", 2)], {}),
        ("no actions", {"tea": 1}, [], {"tea": 1}),
        ("busy day", {"pen": 10, "ink": 1},
         [("sell", "ink", 1), ("add", "ink", 3), ("sell", "pen", 4),
          ("add", "cap", 2), ("sell", "pen", 6)],
         {"ink": 3, "cap": 2}),
    ]

    all_passed = True
    for i, (name, inventory, actions, expected) in enumerate(tests, 1):
        result = update_inventory(dict(inventory), actions)
        if result == expected:
            print(f"Test {i}: PASSED  {name} -> {result}")
        else:
            print(f"Test {i}: FAILED  {name} -> {result} (expected {expected})")
            all_passed = False

    print("-" * 40)
    if all_passed:
        print("ALL TESTS PASSED! Great job!")
    else:
        print("Some tests failed. Keep trying!")
    return all_passed


if __name__ == "__main__":
    run_tests()
