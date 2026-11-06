#!/usr/bin/env python3

import sys
import typing


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: ft_archive_creation.py <file>")
        return
    filename: str = sys.argv[1]
    print("=== Cyber Archives Recovery & Preservation ===")
    print(f"Accessing file '{filename}'")
    try:
        text: typing.IO[str] = open(filename, 'r')
        content: str = text.read()
        print("---")
        print(content, end="")
        print("---")
        print(f"File '{filename}' closed.")
        text.close()
        print("---")
        print("Transform data:")
        transformed_lines = [line + "#" for line in content.splitlines()]
        transformed_content = "\n".join(transformed_lines)
        print(transformed_content)
        print("---")
        new_filename: str = input("Enter new file name (or empty): ")
        if new_filename == "":
            print("Not saving data.")
        else:
            print(f"Saving data to '{new_filename}'")
            new_file: typing.IO[str] = open(new_filename, 'w')
            new_file.write(transformed_content + "\n")
            new_file.close()
            print(f"Data saved in file '{new_filename}'.")

    except (FileNotFoundError, PermissionError) as e:
        print(f"Error opening file '{filename}': {e}")


if __name__ == "__main__":
    main()
