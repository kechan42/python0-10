def garden_operations(operation_number) -> None:
    def test_error_types(error):
        if (error is ValueError):
            print("Caught ValueError: ", end='')
        elif (error is ZeroDivisionError):
            print("Caught ZeroDivisionError: ", end='')
        elif (error is FileNotFoundError):
            print("Caught FileNotFoundError: ", end='')
        elif (error is TypeError):
            print("Caught TypeError: ", end='')
        else:
            return

    while True:
        try:
            if (operation_number == 0):
                print(f"Testing operation {operation_number}...")
                _ = int('abc')
            elif (operation_number == 1):
                print(f"Testing operation {operation_number}...")
                _ = 42/0
            elif (operation_number == 2):
                print(f"Testing operation {operation_number}...")
                _ = open("speak friend and enter")
            elif (operation_number == 3):
                print(f"Testing operation {operation_number}...")
                _ = "add me" + 12345678
            else:
                print(f"Testing operation {operation_number}...")
            print("Operation completed successfully\n")
            print("All error types tested successfully!")
            return
        except (ValueError) as e:
            test_error_types(ValueError)
            print(e)
        except (ZeroDivisionError) as e:
            test_error_types(ZeroDivisionError)
            print(e)
        except (FileNotFoundError) as e:
            test_error_types(FileNotFoundError)
            print(e)
        except (TypeError) as e:
            test_error_types(TypeError)
            print(e)
        break


print('=== Garden Error Types Demo ===')
garden_operations(0)
garden_operations(1)
garden_operations(2)
garden_operations(3)
garden_operations(4)
