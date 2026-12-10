class TempRangeError(Exception):
    pass


def input_temperature(temp_str: str) -> None:
    temp = int(temp_str)
    if (temp >= 0 and temp <= 40):
        return
    elif (temp > 40):
        raise TempRangeError(f"{temp}C is too hot for plants (max 40C)\n")
    elif (temp < 0):
        raise TempRangeError(f"{temp}C is too cold for plants (min 0C)\n")


def test_temperature() -> None:
    def test(temp):
        try:
            print(f"Input data is '{temp}'")
            input_temperature(temp)
            print(f"Temperature is now {temp}C\n")
        except TempRangeError as e:
            print(f"Caught input_temperature error: {e}")
        except Exception as e:
            print(f"Caught input_temperature error: {e}\n")

    print("=== Garden Temperature ===\n")
    test("25")
    test("abc")
    test("100")
    test("-50")
    print("All tests completed - program didn't crash!")


test_temperature()
