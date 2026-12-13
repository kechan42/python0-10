import sys
import typing


if (len(sys.argv) == 2):
    file_name = sys.argv[1]
    print("=== Cyber Archives Recovery ===")
    print(f"Accessing file '{file_name}'")
    try:
        f: typing.IO[str] = open(file_name)
    except (OSError) as e:
        print(f"Error opening file '{file_name}': {e}")
    else:
        try:
            print("---\n")
            for line in f:
                print(line, end='')
            print("\n---")
        finally:
            f.close()
        print(f"File '{file_name}' closed.")
else:
    print("Usage: ft_ancient_text.py <file>")
