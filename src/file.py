"""
File Read & Write Challenge with Error Handling.

This program:
1. Prompts the user for a filename.
2. Reads the file contents (with error handling if the file is missing or unreadable).
3. Creates a modified version of the file (e.g., converts text to uppercase).
4. Saves the modified content to a new file.
"""

from pathlib import Path


def modify_content(content: str) -> str:
    """
    Modify the file content in a specific way.
    In this example, the text is converted to uppercase.

    Args:
        content (str): Original file content.

    Returns:
        str: Modified file content.
    """
    return content.upper()


def read_file(filename: str) -> str:
    """
    Reads the contents of a file.

    Args:
        filename (str): Path to the file.

    Returns:
        str: The file's content.

    Raises:
        FileNotFoundError: If the file does not exist.
        IOError: If there is an error reading the file.
    """
    with open(filename, "r", encoding="utf-8") as file:
        return file.read()


def write_file(filename: str, content: str) -> None:
    """
    Writes content to a file.

    Args:
        filename (str): Path to the output file.
        content (str): Content to write.
    """
    with open(filename, "w", encoding="utf-8") as file:
        file.write(content)


def main() -> None:
    """Main program execution."""
    filename = input("Enter the filename to read: ").strip()

    try:
        # Read original file
        original_content = read_file(filename)

        # Modify the content
        modified_content = modify_content(original_content)

        # Create output filename
        output_file = Path(filename).stem + "_modified.txt"

        # Write the modified content to a new file
        write_file(output_file, modified_content)

        print(f"File successfully modified and saved as '{output_file}'.")

    except FileNotFoundError:
        print("Error: The file does not exist.")
    except IOError:
        print("Error: Unable to read the file.")


if __name__ == "__main__":
    main()
