# Day 8 Step 2: open a file and read it line by line
# NEW: open( ) = open a file | with ... as f: = open it, use it, and CLOSE it automatically when the block ends

# ===================== 1. SETTINGS =====================
log_path = "access.log"                       # the file to read. A relative path = in the folder you run the script from

# ===================== 2. MAIN =====================
line_count = 0                                # counter

with open(log_path, "r") as f:                # open( ) = function | "r" = READ mode | as f = call the open file "f" | : = block starts
    for line in f:                            # looping over a file gives you ONE LINE per round (like a list of lines)
        line = line.strip()                   # .strip( ) removes the \n newline at the end of each line (Day 2)
        line_count += 1
        print(f"{line_count}: {line}")        # print the line number and the line

# NOT indented = after the with block. The file is already CLOSED here
print(f"Read {line_count} lines from {log_path}")