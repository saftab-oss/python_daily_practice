import csv

# with open("metrics.csv", "w", newline="" ) as f:
#     writer = csv.writer(f)
#     writer.writerow(["host","cpu", "mem"])
#     writer.writerow(["web1", 85, 60])
#     writer.writerow(["db1", 91, 88])

    

#output 
# host,cpu,mem
# web1,85,60
# db1,91,88

##readeing data from our metrics filwe which we created above
# with open("metrics.csv", newline="") as f:
#     reader= csv.reader(f)
#     for row in reader:
#             print(row[1])


# with open("metrics.csv", newline="") as f:
#      reader = csv.reader(f)
#      header = next(reader) #skip the header row

#      for row in reader:
#           if int(row[1]) > 80:   #change the row[1] to int and compare with 80
#                print(row[0])     # print row[0] names

# #out put 
# #web1
# #db1


# csv.writer writes the first row with a Windows line ending:
# "host,cpu\r\n"

# Python's open() sees that \n and "helpfully" converts it to \r\n, turning the ending into \r\r\n:
# "host,cpu\r\r\n"

# When you open that file in Notepad, Excel, or a text editor, it sees two line breaks and shows extra blank lines:

# Step 1: csv.DictReader
# With csv.reader, you had to skip the header yourself with next(reader) and remember that row[0] is host and row[1] is cpu.

# csv.DictReader does both for you automatically:

# It grabs the first line (host,cpu,mem) and uses it as dictionary keys.

# Every row after that comes out as a Python dictionary, so you grab values by name (row["host"], row["cpu"], row["mem"]).

# Just like csv.reader, every value is still a string—so math still needs int(row["cpu"]).

# import csv

# with open ("metrics.csv", newline="") as f:
#      reader = csv.DictReader(f)
#      for row in reader:
#           print(row["host"], row["cpu"])
##output 
# web1 85
# db1 91


#dictwriter


# writer takes a list and relies on order; DictWriter takes a dict and matches values by column name.

#{"host": "web1", "cpu": "85", "status": "ok"}

# {"status": "critical", "host": "db1", "cpu": "91"} (intentionally out of order to see DictWriter line it up for you)

import csv

rows = [
    {"host": "web1", "cpu": "85"},
    {"cpu": "91", "host": "db1"},  # Notice the keys are reversed!
]

with open("out.csv", "w" ,newline="") as f:
    writer = csv.DictWriter(f,fieldnames=["host", "cpu"])
    writer.writeheader() ## just print host,cpu first row header
    for row in rows:
        writer.writerow(row)
# output 
#host,cpu comes from writer.writeheader()
#web1, 85 comes from csv.Dictwriter(f,fieldname["host", cpu])
#db1,91 comes from same writer variable
#we loop though  rows and did writer.writerow(row)

# writerows() (plural)
# Earlier, you had to call writer.writerow(...) once per line (or put it inside a for loop).

# writer.writerows(rows) lets you skip the loop when you already have a list of lists ready to go—it writes every row in a single call:


import csv
rows = [
    ["host", "cpu"],
    ["web1", "85"],
    ["db1", "92"],
]

with open("outside.csv", "w", newline="") as f:
    writer = csv.writer(f) #set up the csv writer tool for file f
    writer.writerows(rows) ## actually write all the rows into the file


# writer = csv.writer(f) — Sets up the tool (doesn't write anything yet).
# It wraps your open file (f) in a csv.writer object and saves it in a variable named writer. At this point, the file is still completely empty. It just gives you a tool that knows how to format commas, quotes, and line endings for f.

# writer.writerows(rows) — Actually writes the data.
# Now you use that writer tool you just created, hand it your list of lists (rows), and it formats each row and writes all of them into outside.csv.

import csv

#lists inside list , list use commas to seperate
notes = [
    ["host" , "note"],
    ["web1", "high load,investigating"],
    ["db1", "backup failed, retrying"]


]

with open("notes.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerows(notes)
# csv.writer strips Python string quotes and only adds quotes in the file when a value
# contains a comma (or quotes/newline), keeping that whole value in one column.
#without csv.writer it will treat it as 3 rows web,high load, investigation but with csv.writer it will trat it correctly web1,"highload and investigating" 