import os
import re
from prettytable import PrettyTable

def normalize_text(text):
    """Convert text to lowercase and remove extra spaces/newlines."""
    text = text.lower()
    text = re.sub(r"\s+", " ", text).strip()
    return text

def normalize_file_lines(file_path):
    """Read the file, normalize each line, and return as a set of lines."""
    with open(file_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    return {normalize_text(line) for line in lines if line.strip()}

def compare_files(file1, file2):
    """Compare two text files ignoring case, line order, and spacing."""
    if not os.path.exists(file1) or not os.path.exists(file2):
        print("❌ One or both file paths are invalid.")
        return

    norm_lines1 = normalize_file_lines(file1)
    norm_lines2 = normalize_file_lines(file2)

    if norm_lines1 == norm_lines2:
        print("✅ The files contain the same text (ignoring case, line order, and spacing).")
    else:
        print("❌ The files are different.\n")

        missing_in_file2 = norm_lines1 - norm_lines2
        missing_in_file1 = norm_lines2 - norm_lines1

        # Combine into one table
        table = PrettyTable()
        table.field_names = ["S.No", f"Only in {os.path.basename(file1)}", f"Only in {os.path.basename(file2)}"]

        # Pad the shorter list so both columns align
        max_len = max(len(missing_in_file2), len(missing_in_file1))
        col1 = list(sorted(missing_in_file2)) + [""] * (max_len - len(missing_in_file2))
        col2 = list(sorted(missing_in_file1)) + [""] * (max_len - len(missing_in_file1))

        for i, (val1, val2) in enumerate(zip(col1, col2), start=1):
            table.add_row([i, val1, val2])

        print(table)


if __name__ == "__main__":
    # 🔹 Put your file paths here
    file1 = r"C:\Input_file_a.txt"
    file2 = r"C:\Input_file_b.txt"

    compare_files(file1, file2)
