import sys
import re


def search(pattern, filename, context=2):
    try:
        with open(filename, "r") as file:
            lines = file.readlines()


        for i,line in enumerate(lines):
            changed_line = re.sub(r"\b" + pattern + r"\b",
                lambda m: "<" + m.group().upper() + ">", line)
            if changed_line != line:
                print(f"{i}: {changed_line}", end="")
        print("")


    except FileNotFoundError:
        print(f"File '{filename}' not found.")


if __name__ == "__main__":
    if len(sys.argv) == 3:
        search(sys.argv[1], sys.argv[2])
    else:
        print("Usage: python search.py search <pattern> <file>")