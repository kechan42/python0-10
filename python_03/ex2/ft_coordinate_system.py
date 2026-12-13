import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        coords: list[float] = []
        parse = input("Enter new coordinates as floats in format 'x,y,z': ")
        raw_coords = parse.split(',')
        count = 0
        for element in raw_coords:
            count += 1
        if (count != 3):
            print("Invalid syntax")
            continue
        for element in raw_coords:
            try:
                coords.append(float(element))
            except ValueError as e:
                print(f"Error on parameter '{element.strip()}': {e}")
                break
        else:
            return (coords[0], coords[1], coords[2])


def coord_calc(a: tuple[float, float, float],
               b: tuple[float, float, float],
               center: bool = False) -> None:
    try:
        distance: float = math.sqrt((b[0]-a[0])**2
                                    + (b[1]-a[1])**2 + (b[2] - a[2])**2)
        if not center:
            print("Distance between the ", end='')
            print(f"2 sets of coordinates: {distance:.4f}")
        else:
            print(f"Distance to center: {distance:.4f}\n")
    except Exception as e:
        print(e)


print("=== Game Coordinate System ===\n")
print("Get a first set of coordinates")
x = get_player_pos()
print(f"Got a first tuple: {x}")
print(f"It includes: X={x[0]}, Y={x[1]}, Z={x[2]}")
coord_calc(x, (0.0, 0.0, 0.0), True)
print("Get a second set of coordinates")
y = get_player_pos()
coord_calc(x, y)
