import math


class InputError(Exception):
    pass


def get_player_pos() -> list[float]:
    while True:
        coords = []
        i = 0
        prev_comma = 0
        comma_count = 0
        parse = str(input("Enter new coordinates as floats in format 'x,y,z': "))
        try:
            while (i < len(parse)):
                if (parse[i] == ','):
                    if (comma_count <= 1):
                        coords.append(float(parse[prev_comma:i]))
                        prev_comma = i + 1
                        comma_count += 1
                elif (comma_count == 2):
                    coords.append(float(parse[prev_comma:]))
                    comma_count += 1
                i += 1
            if len(coords) != 3:
                raise InputError
            return coords
        except (Exception, InputError) as e:
            if (e != InputError and len(coords) != 0):
                print(f"Error on parameter '{parse[prev_comma:i]}': {e}")
            elif (len(coords) != 3 and len(coords) != 0):
                print("Insufficient number of variables.")
            else:
                print(f"Invalid syntax.")
    print(coords)



def coord_calc(a: list, b: list, center: bool = False) -> None:
    try:
        distance= math.sqrt((b[0]-a[0])**2 + (b[1]-a[1])**2 + (b[2] - a[2])**2)
        if not center:
            print(f"Distance between the 2 sets of coordinates: {distance:.4f}")
        else:
            print(f"Distance to center: {distance:.4f}\n")
    except Exception as e:
        print(e)

print("=== Game Coordinate System ===\n")
print("Get a first set of coordinates")
x = get_player_pos()
print(f"Got a first tuple: {x[0], x[1], x[2]}")
print(f"It includes: X={x[0]}, Y={x[1]}, Z={x[2]}")
coord_calc(x, [0,0,0], True)
print("Get a second set of coordinates")
y = get_player_pos()
coord_calc(x, y)
