import sys
import typing

file_lines: list[str] = []
new_lines: list[str] = []

if (len(sys.argv) == 2):
    file_name = sys.argv[1]
    print("=== Cyber Archives Recovery & Preservation ===")
    print(f"Accessing file '{file_name}'")
    try:
        f: typing.IO[str] = open(file_name)
    except (OSError) as e:
        print(f"[STDERR] Error opening file '{file_name}': {e}",
              file=sys.stderr)
    else:
        try:
            print("---\n")
            for line in f:
                print(line, end='')
                file_lines.append(line)
            print("\n---")
        finally:
            f.close()
        print(f"File '{file_name}' closed.\n")

        print("Transform data:")
        print("---\n")
        for line in file_lines:
            nlines = line.rstrip("\n") + "#"
            print(f"{nlines}")
            new_lines.append(nlines+"\n")
        print("\n---")

        sys.stdout.write("Enter new file name (or empty): ")
        sys.stdout.flush()
        new_fn = sys.stdin.readline().strip()
        if (new_fn == ""):
            print("Not saving data.")
        else:
            print(f"Saving data to '{new_fn}'")
            try:
                nf: typing.IO[str] = open(new_fn, "w")
            except (OSError) as e:
                print(f"[STDERR] Error opening file '{new_fn}': {e}",
                      file=sys.stderr)
                print("Data not saved.")
            else:
                try:
                    for line in new_lines:
                        nf.write(line)
                finally:
                    nf.close()
                print(f"Data saved in file '{new_fn}'.\n")

else:
    print("Usage: ft_stream_management.py <file>")
