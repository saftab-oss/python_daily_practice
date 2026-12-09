# Day 3 Step 2: adding, removing and checking items

servers = ["web01", "web02", "db01"]

servers.append("web03")          # .append() adds ONE item to the END of the list
print(servers)                   # ['web01', 'web02', 'db01', 'web03']

servers.remove("web02")          # .remove() deletes the first item with this exact value
print(servers)                   # ['web01', 'db01', 'web03']

servers[0] = "web01-new"         # replace the item at index 0 with a new value
print(servers)                   # ['web01-new', 'db01', 'web03']

print("db01" in servers)         # in = is this item somewhere in the list? True
print("web02" in servers)        # False: we removed it

servers.sort()                   # .sort() puts the list in order (A-Z for text, smallest first for numbers). It changes the list itself
print(servers)                   # ['db01', 'web01-new', 'web03']