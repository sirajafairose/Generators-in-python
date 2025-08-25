#Word-by-Word File Speaker

import string

def word_stream(filename):
    """Generator that yields one word at a time lazily."""
    with open(filename, "r") as f:
        for line in f:
            # Strip punctuation
            line = line.translate(str.maketrans("", "", string.punctuation))
            # Split into words
            for word in line.strip().split():
                yield word


# --- Example usage ---
filename = "paragraph.txt"

# Create a sample paragraph file for demo
with open(filename, "w") as f:
    f.write("Hello, world! This is a test paragraph.\n")
    f.write("It has multiple lines, punctuation, and words for streaming.\n")

print("Streaming words lazily from file:")
for word in word_stream(filename):
    print(word)
