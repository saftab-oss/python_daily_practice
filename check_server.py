from devops_utils import disk_percent , get_timestamp

# went to that file and import both functions
used =78
total =100
percent = disk_percent(used, total) # call disk_perecent function from devops_utils module
print (f"{get_timestamp()} Disk usage is at {percent}%")

if percent > 75:
    print("WARNING Disk usage above 75% threshold!")

#"""
# Step 13 Summary: Python Modules & Multi-File Architecture
# - A module is simply any .py file containing reusable functions or constants.
# - Keeping helper functions in a separate file (devops_utils.py) avoids duplicating code across scripts.
# - Import functions using the filename without .py: `from devops_utils import disk_percent, get_timestamp`.
# - Python automatically finds local modules when they live in the same folder as the main script.
# - Keep helper modules free of top-level print() or execution code so importing them has no side effects.
# - Always include parentheses () when calling an imported function (e.g., get_timestamp()) to run it rather than referencing the function object.
# """