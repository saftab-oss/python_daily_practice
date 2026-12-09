# Day 3 Step 1: create a list and read items from it

servers = ["web01", "web02", "db01"]    # [ ] creates a list. Items are separated by commas and keep this order

print(servers)                          # the whole list, with brackets and quotes
print(servers[0])                       # [0] = the FIRST item: web01. Python counts from 0
print(servers[1])                       # [1] = the second item: web02
print(servers[-1])                      # [-1] = the LAST item: db01. Negative numbers count from the end
print(len(servers))                     # len() = how many items: 3
print(servers[3])
ports = [22, 80, 443]                   # a list of numbers (int). No quotes, so they're real numbers
print(ports[2])                         # [2] = third item: 443