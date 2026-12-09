# Day 3: server inventory using a list: create, append, remove, in, len, sort, [index]

servers = ["web02", "db01", "web01"]           # current servers (not in order)

print(f"Starting inventory: {servers}")       # f-string can print the whole list
print(f"Server count: {len(servers)}")        # len() = how many servers

servers.append("cache01")                     # a new server was built, so add it to the end
print(f"Added cache01: {servers}")

decommission = "web02"                        # a server being retired
if_present = decommission in servers          # in = True if it's in the list (check BEFORE removing, or .remove() errors)
print(f"Is {decommission} in inventory? {if_present}")

servers.remove(decommission)                  # take it out of the list
print(f"Removed {decommission}: {servers}")

servers.sort()                                # put names in A-Z order for a clean report
print(f"Sorted inventory: {servers}")

print(f"First server: {servers[0]}")          # [0] = first after sorting
print(f"Last server : {servers[-1]}")         # [-1] = last after sorting
print(f"Final count : {len(servers)}")