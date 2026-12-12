class GardenError(Exception):
    def __init__(self, message: str = "Unknown garden error") -> None:
        super().__init__(message)


class PlantError(GardenError):
    def __init__(self, message: str = "Unknown plant error") -> None:
        super().__init__(message)


class WaterError(GardenError):
    def __init__(self, message: str = "Unknown water error") -> None:
        super().__init__(message)


def water_monitor(water_level: int) -> None:
    if (water_level >= 200):
        print("Water is sufficient!")
    else:
        raise WaterError("Not enough water in the tank!")


def sunlight_monitor(sun_level: int) -> None:
    if (sun_level <= 10 and sun_level > 0):
        print("Sun is optimal!")
    else:
        raise PlantError("The tomato plant is wilting!")


def error_test(error: type[GardenError] = GardenError) -> None:
    if (error is PlantError):
        print("Testing PlantError...")
        try:
            sunlight_monitor(20)
        except PlantError as e:
            print(f"Caught PlantError: {e}\n")
    elif (error is WaterError):
        print("Testing WaterError...")
        try:
            water_monitor(100)
        except WaterError as e:
            print(f"Caught WaterError: {e}\n")
    else:
        print("Testing catching all garden errors...")
        try:
            sunlight_monitor(-255)
        except GardenError as e:
            print(f"Caught GardenError: {e}")
        try:
            water_monitor(-255)
        except GardenError as e:
            print(f"Caught GardenError: {e}\n")
        return


print("=== Custom Garden Errors Demo ===\n")
error_test(PlantError)
error_test(WaterError)
error_test()
print("All custom error types work correctly!")
