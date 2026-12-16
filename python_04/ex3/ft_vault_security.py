def secure_archive(fn: str, rw: str = "r",
                   content: str = "") -> tuple[bool, str]:
    try:
        if (rw == "w"):
            with open(fn, "w") as f:
                f.write(content)
                line_out = "Content successfully written to file"
            print(f"TEST: {f.closed}")
            return (True, line_out)
        elif (rw == "r"):
            with open(fn, "r") as f:
                line_out = f.read()
            return (True, line_out)
        return (False, f"Invalid mode '{rw}'")
    except (OSError) as e:
        return (False, str(e))


print("=== Cyber Archives Security ===")
print("Using 'secure_archive' to read from a nonexistent file:")
print(secure_archive("foo", "r"), end='\n\n')
print("Using 'secure_archive' to read from an inaccessible file:")
print(secure_archive("illegal.txt", "r"), end='\n\n')
print("Using 'secure_archive' to read from a regular file:")
result = secure_archive("ancient_fragment.txt", "r")
print(result, end='\n\n')
print("Using 'secure_archive' to write to a new file:")
print(secure_archive("new.txt", "w", result[1]), end='\n\n')
print(secure_archive("new.txt"), end='\n\n')
