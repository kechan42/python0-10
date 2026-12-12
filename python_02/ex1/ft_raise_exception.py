class TempRangeError(Exception):
    pass


def input_temperature(temp_str: str) -> int:
    temp = int(temp_str)
    if (temp > 40):
        raise TempRangeError(f"{temp}°C is too hot for plants (max 40°C)")
    elif (temp < 0):
        raise TempRangeError(f"{temp}°C is too cold for plants (min 0°C)")
    else:
        return temp


def test_temperature() -> None:
    def test(temp: str) -> None:
        try:
            print(f"Input data is '{temp}'")
            input_temperature(temp)
            print(f"Temperature is now {temp}°C")
        except Exception as e:
            print(f"Caught input_temperature error: {e}")
        print()

    print("=== Garden Temperature Checker ===\n")
    test("25")
    test("abc")
    test("100")
    test("-50")
    print("All tests completed - program didn't crash!")


test_temperature()
