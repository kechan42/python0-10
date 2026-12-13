def garden_operations(operation_number: int) -> None:
    if (operation_number == 0):
        int('abc')
    elif (operation_number == 1):
        42/0
    elif (operation_number == 2):
        open("/non/existent/file")
    elif (operation_number == 3):
        "add me" + 12345678


def test_error_types() -> None:
    print('=== Garden Error Types Demo ===')
    i: int = 0
    while i < 5:
        print(f"Testing operation {i}...")
        try:
            garden_operations(i)
            print("Operation completed successfully")
        except ValueError as e:
            print(f"Caught ValueError: {e}")
        except ZeroDivisionError as e:
            print(f"Caught ZeroDivisionError: {e}")
        except FileNotFoundError as e:
            print(f"Caught FileNotFoundError: {e}")
        except TypeError as e:
            print(f"Caught TypeError: {e}")
        i += 1
    print("\nAll error types tested successfully!")


test_error_types()
