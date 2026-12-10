class GardenError(Exception):
    pass


class PlantError(GardenError):
    pass


class WaterError(GardenError):
    pass


def water_monitor(water_level: int):
    if (water_level >= 200):
        print("Water is sufficient!")
    else:
        raise WaterError("Not enough water in the tank!")


def sunlight_monitor(sun_level: int):
    if (sun_level <= 10 and sun_level > 0):
        print("Sun is optimal!")
    else:
        raise PlantError("The tomato plant is wilting!")


def error_test(error) -> None:
    if (error is PlantError):
        print("Testing PlantError...")
        try:
            sunlight_monitor(20)
            print("")
        except PlantError as e:
            print(f"Caught PlantError: {e}\n")
    elif (error is WaterError):
        print("Testing WaterError...")
        try:
            water_monitor(100)
            print("")
        except WaterError as e:
            print(f"Caught PlantError: {e}\n")
    else:
        print("Testing catching all garden errors...")
        try:
            sunlight_monitor(-255)
        except GardenError as e:
            print(f"Caught GardenError: {e}")
            pass
        try:
            water_monitor(-255)
        except GardenError as e:
            print(f"Caught GardenError: {e}\n")
            pass
        return


print("=== Custom Garden Errors Demo ===\n")
error_test(PlantError)
error_test(WaterError)
error_test("")
print("All custom error types work correctly!")
