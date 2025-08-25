#Custom CSV Row Reader

def csv_reader(filename):
    with open(filename, "r") as f:
        # skip header
        next(f)
        for line in f:
            row = line.strip()
            if not row:       # skip empty lines
                continue
            if "END" in row:  # stop when END keyword appears
                break
            yield row


# --- Example usage ---
filename = "data.csv"

# Create a sample CSV file for demo
with open(filename, "w") as f:
    f.write("id,name,qty\n")
    f.write("1,Laptop,5\n")
    f.write("2,Mouse,10\n")
    f.write("3,Keyboard,2\n")
    f.write("4,END,0\n")  # will stop here
    f.write("5,Tablet,7\n")

# Use the generator
print("Reading CSV lazily:")
for row in csv_reader(filename):
    print(row)

