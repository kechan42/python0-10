import sys


class InputError(Exception):
    pass

def parse_input() -> dict[str, int]:
    inv: dict[str, int] = {}
    raw_input = sys.argv[1:]
    for element in raw_input:
        item = element.split(':')
        if (len(item) != 2 or item[0] == ''):
            print(f"Error - invalid parameter '{element}'")
            continue
        name = item[0]
        try:
            quantity = int(item[1])
        except ValueError as e:
            print(f"Quantity error for '{name}': {e}")
            continue
        if quantity < 0:
            print(f"Quantity error for '{name}': ", end='')
            print("quantities must be positive")
            continue
        if name in inv:
            print(f"Redundant item '{item}' - discarding: ", end='')
            continue
        inv[name] = quantity
    return inv

print("=== Inventory System Analysis ===")
inv = parse_input()
print(f"Got inventory: {inv}")
print(f"Item list: {list(inv.keys())}")

item_total = 0
for element in inv:
    item_total += inv[element]
print(f"Total quantity of the {len(inv)} items: {item_total}")

if len(inv) > 0:
    largest_n = 0
    ln_key = ""
    smallest_n = list(inv.values())[0]
    sn_key = list(inv)[0]
    for element in inv:
        if (inv[element] > largest_n):
            largest_n = inv[element]
            ln_key = element
        if (inv[element] < smallest_n):
            smallest_n = inv[element]
            sn_key = element
        print(f"Item {element} represents ", end='')
        print(f"{((inv[element]/ item_total) * 100):.1f}%")

    print(f"Item most abundant: {ln_key} with quantity {largest_n}")
    print(f"Item least abundant: {sn_key} with quantity {smallest_n}")

inv.update({"magic_item": 1})
print(f"Updated inventory: {inv}")
