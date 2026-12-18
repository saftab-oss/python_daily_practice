# #open(path, "r") opens a file for reading.
# read() returns the whole file as one string.
# readlines() returns a list of lines; looping over the file yields one line at a time.
# close() releases the file when you are done.

# try:
#    with open("/var/test.txt", "r") as f:
#     lines= f.readlines()
#    print(len(lines), "lines")

# except FileNotFoundError:
#   print("no file found")


# path = "/etc/hosts"
# try:
#     with open(path, "r") as f:
#        for line in f:
#           print(line.strip())
# except FileNotFoundError:
#    print(f"No file found : {path}")


# with open("deploy.log", "r") as f:
#    text = f.read() #read the whole file as once

# print (text)



# with open("deploy.log", "r") as f:
#    text = f.readline() #read the first line 

# print (text)



# with open("deploy.log", "r") as f:
#    text = f.readlines() # turn line into list

# print (text)


# with open("deploy.log", "r") as f:
#     for line in f:
#         print(line.strip()) #strip each line



# with open("deploy.log", "r") as f:
#     for line in f:
#         if " installed " in line:
#             print(line.strip())


# with open("deploy.log", "r") as f:
#     first = f.readline()
#     second = f.readline()

# print("1st:", first.strip())
# print("2nd:", second.strip())



# with open("deploy.log", "r") as f:
#     lines = f.readlines()

# print("Total lines:", len(lines))

# for line in lines:
#     if "INFO" in line:
#         print(line.strip())

# with open("report.txt", "w") as f:
#     f.write("build 1 started\n")
#     f.write("build 1 succeeded\n")


# with open("report.txt","w") as f: # this will override the report.txt with new value
#     f.write("build 2 started\n")


# #append and will add in exisitng
# with open("report.txt", "a") as f:
#     f.write("build 2 succeeded\n")

# hosts = ["web1\n", "web2\n", "web3\n"]
# with open("hosts.txt", "w") as f:
#     f.writelines(hosts)

    #The difference is how many strings you hand in at once: write() takes one string, while writelines() takes a list (or collection) of strings and dumps them back to back.

    ##pathLIB

from pathlib import Path


# base = Path("/etc/myapp")
# config = base / "config.yaml"

# print(config)
# print(config.name)

# #Path(...) turns a plain text path into an object that knows how to handle file operations—and it doesn't care that /etc/myapp/config.yaml doesn't actually exist on your machine yet.

# / glues folder and file names together cleanly (instead of messing with "+" and manual slashes).

# .name pulls off just the filename at the end (config.yaml).


# log_file = Path("report.txt")
# if log_file.exists():
#     print(log_file.read_text()) #just read the text using .read_text()
# else:
#     print("file not found", log_file)


#     #log_file = Path("deploy.log") # smart path object
# log_file.exists()             # asks the OS: is this file actually there?
# log_file.read_text()          # opens, reads the whole file, and closes it
# Path("/etc") / "myapp"        # joins path pieces cleanly on any OS

    
#Path("deploy.log") creates a Path object pointing to the deploy.log already sitting in your folder.   .exists() returns True if the file is really on disk (or False if it isn't), so your script can handle a missing file cleanly instead of crashing with FileNotFoundError..read_text() is the one-line shortcut for with open("deploy.log", "r") as f: f.read() — it opens the file, reads the whole thing as a single string, and closes it automatically.

#using write
# note = Path("note.txt") 
# note.write_text("done\n") #created file name notes.txt using write.text() and done in written inside the note.txt
# print(note.read_text()) #read the file which was just created

# for entry in Path(".").iterdir():
#     if entry.is_file():
#         print(entry.name) 

#.iterdir() stands for iterate directory—it's Python's built-in version of running ls on a folder, except instead of printing plain text names, it hands your loop one Path object at a time.

# for entry in sorted(Path(".").iterdir()):
#     if entry.is_file() and entry.suffix == ".py":  # .suffix is the extension
#         print(entry.name)

# for entry in Path("/home/syedaftab04/go").iterdir():
#     print(entry.name)

#iterdir() prints a Path for every entry in a folder:

# for entry in Path(Path.home() / "GoLang").iterdir():
#     if entry.is_file():
#         print(entry.name)


# To actually dig into those lesson subfolders and pull out your .go files, swap .iterdir() for .rglob("*.go") (recursive glob):

for entry in sorted((Path.home() / "GoLang").rglob("*.go")): #find .go files inside golang folder
    if entry.is_file():
        print(entry)



#LAb TASK
from pathlib import Path

log_file = Path("app.log")
output_file = Path("error-count.txt")

count = 0

with open(log_file, "r") as f: #open logfile (app.log) and "r" means read
    for line in f:
        if "ERROR" in line:
            count = count + 1

output_file.write_text(str(count))


