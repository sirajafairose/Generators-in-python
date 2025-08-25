#Directory File Scanner

import os

def txt_file_walker(root_dir, max_files=None):
    """Generator to walk through a directory and yield .txt files lazily."""
    count = 0
    # Walk through the directory tree
    for dirpath, dirnames, filenames in os.walk(root_dir):
        # Filter only .txt files using generator expression
        txt_files = (os.path.join(dirpath, f) for f in filenames if f.endswith('.txt'))
        for file_path in txt_files:
            yield file_path
            count += 1
            if max_files and count >= max_files:
                # StopIteration raised automatically when generator ends
                return


# --- Example usage ---
root_directory = "."   # current directory
max_files_to_show = 5

print(f"Listing up to {max_files_to_show} .txt files:")
for file in txt_file_walker(root_directory, max_files=max_files_to_show):
    print(file)
