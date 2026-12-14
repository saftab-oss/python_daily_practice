# servers = ["web-01", "web-02", "db-01"]
# for server in servers:
#     print("checking", server)

#     #On each pass, the variable after for (here server) holds the next item. The indented block runs once per item. The loop ends when the list runs out.

#     #using range

#     for i in range(4):
#         print("This is a test", i)

#         ## range can take upto 3 arguments 
        
#     for i in range(5,10): # this will print from 5-10 number
#         print("Numbers are : ", i)

#     for number in range(0,12,2): # countr from 0 -12 but last 2 is you keep adding 2 so 0+2, 2+2, 4+2 
#         print(number)


#     #hile loops - it checks the condition before printing
    
#     Tries = 3
#     while Tries < 4:
#         print("keeping trying hard", Tries)
#         Tries = Tries + 1

    #loop over list

# servers = ["web-01", "web-02", "web-03"]
# for s, servers in enumerate(servers):
#     print(s, servers) #0 web-01, 1 web-02, web-03

    #Sometimes you want the position as well as the item. enumerate hands you both:
    #That prints 0 web-01, 1 web-02, 2 db-01. enumerate counts from 0 by default.


#loop over dictionary

# ports = {"web": 8080, "db": 5432}
# for name in ports:
#     print(name, ports[name])
    #'ports["web"]' unlocks the value attached to that key (8080)
    #by default loop runs and find key and then port[name] this name inside list will go and find the value for each key in the loop


#for getting key and value in one step use item
# ports = {"web": 8080, "db": 5432}
# for name,ports in ports.items():
#     print(name, "listens on", ports)
# name and ports are just custom name .items provide us key and value pairs
# name goes into name and port(value) goes into ports
# we just print name and then value web 8080 db 5432

#.keys() it only gives keys
# ports = {"web": 8080, "db": 5432}

# # .keys() hands over only the keys ("web", "db")
# for name in ports.keys():
#     print(name)

# #.value(): only going to print value
# for value in ports.values():
#  print(value)


# #This code adds all the values in ports together and prints the final sum (13512).
# ports = {"web": 8080, "db": 5432}
# total = 0
# for port in ports.values():
#  total = total + port
# print(total)


#break using break
# servers = ["web-01", "web-02", "db-01"]
# for server in servers:
#     if server == "db-01":
#         print("found the database")
#         break ## loops breaks after this

#     ## using count

# counts = [12, 0, 45, 0, 7]
# for count in counts:
#     if count == 0:
#         continue ## will skip the 0 and will print rest
#     print("processing", count)


log_counts = [1200, 340, 0, 875, 1500, 0, 623]

total_lines = 0
empty_files = 0
largest = 0
FILES = len(log_counts)

#sum of the list
for i in log_counts:
  total_lines = total_lines + i
print("The sum is : " , total_lines)

#county empty_file total time there is a zero o

for i in log_counts:

  if i == 0:
    empty_files = empty_files + 1

    #finding the largest

for i in log_counts:

  if i > largest:
    largest = i

print(f"FILES: {len(log_counts)}")
print(f"TOTAL LINES: {total_lines}")
print(f"EMPTY FILES: {empty_files}")
print(f"LARGEST: {largest}")





