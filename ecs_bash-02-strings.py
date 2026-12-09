# full = "web" + "-" + "01"   # "web-01"
# rule = "=" * 20              # twenty equals signs
# print(full)
# print(rule)

# to find length of the string
# print(len("Web-01"))

#strip removed white space

# raw = "   web-01\n"
# print(raw.strip())

# print(raw.upper())
# print(raw.lower())

##split and join

# command = "show   ip   interface   brief"
# parts = command.split()
# jojo = " ".join(parts)
# print(parts)
# print(jojo)



# config_line = "host=web-01"
# key, value = config_line.split("=")
# Task = " " .join(config_line)
# print(key)    # Output: host
# print(value)
# print(Task)

# names = ["web", "api", "monitor"]
# print(", ".join(names))   # "web, api, monitor"

#replace text .replace("old","new")

# print("web-01".replace("-","_"))

#in operator
# line = "Error is going on"
# if "error" in line:
#     print("there is an error")
# else:
#     print("No error detected")

#f string to join the string
# host = "web-01"
# port = 8080
# print(f" Server {host} is running on : {port}")
# print(f"host is {host.upper()}")
# print(f"host is {host.lower()}")


#formatting number - only get the number we select in this case 3 decimal place

# ratio = 0.75123
# print(f"usage {ratio:.3f}")  

#prinitng a variable and its value
# port = 90
# print(f"{port=}")

# name = "IQRA KHALID"
# print(name[1])
# print(name[0])

# #slicing the range
# print(name[0:3])
# print(name[3:6])

# name = "zimbu azam"
# #print(name[5:])
# print(name[:4])
# #print(name[3:])
# print(name[5:])

# Think of the colon : as a divider between [start : stop]:
# • Before the : (Start): Blank means start at the beginning (0).
# • After the : (Stop): 4 means stop right before index 4.

# • Before the : (Start): 5 means start cutting right at index 5 (which is the space between the two words). Unlike the stop index, the start index is included.
# • After the : (Stop): Blank means keep going all the way to the end of the string (index 10).

raw_hostname = "Web_Server_01"
status = "error"

## strip remove the white spaces, lower it and replace the _ with -
clean_hostname = raw_hostname.strip().lower().replace("_","-")

# change it to upper case
New_status = status.upper()

code = clean_hostname[:3]
## :3 means start at 0 end before 3 so we get 0,1,2
print(f"{clean_hostname} status={New_status} code={code}")


