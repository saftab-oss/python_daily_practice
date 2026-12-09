
# ##LIST [] anything inside this
# servers = ["web-01", "web-02", "db-01"]
# print(servers[2])
# servers.append("cache_01")
# print(servers)
# servers.insert(0,"new_web01")
# print(servers)


#Lists are mutable
# nums = [10, 20, 30, 40, 50]
# print(nums[:3]) #same concept of slicing
# print(nums[0:4]) ##[10, 20, 30, 40]
# print(nums[2:]) #[30, 40, 50]

##changing the item in place and appending
servers = ["Data_01", "Data_02", "Data_03"]
# servers[1] = "Data_04"
# print(servers)
# servers.append("Data_07")
# print(servers)


#remove
# servers.remove("Data_01")
# print(servers)

# #insert
# servers.insert(3, "Data_9")
# print(servers)

# #pop pop removes an item by index and hands it back to you. With no index it removes and returns the last item
# last = servers.pop()
# print(last)

#len
# servers = ["web-01", "web-02", "db-01"]
# print(len(servers))

# #sorting - sort different by alphabat or numeric order

# num = [46 , 32 , 11, 50, 102]
# print(sorted(num))

#In command check true of false
# Kar = ["Karachi", "Lahore", "islamabad"]
# print("Karachi" in Kar)
# print("Multan" in Kar)

# #index printing
# print(Kar.index("Karachi"))
# print(Kar.index("Lahore"))


# Starts with this list of hostnames: web-02, db-01, web-01.
# Appends a new host, cache-01, to the list.
# Prints a line in the form Total servers: N, where N is the number of hosts in the list.
# Prints the list sorted alphabetically, exactly as Python displays a list (for example ['cache-01', 'db-01', 'web-01', 'web-02']).
# Prints a line in the form First: <host>, where <host> is the first hostname in alphabetical order.

hostname = [ "web-02", "db-01", "web-01"]
hostname.append("cache-01")
print(f"Total servers: {len(hostname)}")
print(sorted(hostname))
print(f"First: {sorted(hostname)[0]}")


