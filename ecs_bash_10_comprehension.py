# #normal loop without comprehension

# rg_list = ["prod-rg", "dev-rg", "test-rg", "stage-rg"]
# deploy_rgs = [] # create an empty list

# for rg in rg_list: #rg stores temp variable from rg_list 
#     if rg != "test-rg": # if rg ! ="test-rg" add it into the list 
#         deploy_rgs.append(rg)
# print(deploy_rgs) #deploy_rgs append means add into this list variable stored in rg on each itteration

# # Result: ['prod-rg', 'dev-rg', 'stage-rg']


# ##second example for same loop without comprehension without if
# rg_list = ["prod-rg", "dev-rg", "test-rg", "stage-rg"]
# new_list = []

# for rg in rg_list:
#     new_list.append(rg)
# print(new_list)

# #basic comprehension
# ports = [22, 80, 443]
# my_ports = [port for port in ports] #my_port new list # port is a variable then we run for loop - for port in ports
# print(my_ports)

# #using upper
# regions = ["east-us", "west-us", "central-us"]
# new_reg = [r.upper() for r in regions] # we use that variable and use .upper() and same loop
# print(new_reg)


# #comprehension using if statement
# IPS=["10.0.0.1", "192.168.1.1", "10.0.0.5"] #define set
# private_10 = [ip for ip in IPS if ip.startswith("10.")] #define new set + using if ip(variable).startwith("10."), this prints private IP only
# print(private_10)


# #combining .upper() and if statement inside comprehension
# rg_list = ["prod-rg", "dev-rg", "test-rg", "stage-rg"]
# New_List =[r.upper() for r in rg_list if r !="test-rg"]
# print(New_List)

# #filter using greater then sign
# ports = [8080, 22, 443, 9090, 80]
# high = [p for p in ports if p >= 1024]
# print(high)   # [8080, 9090]

# #loop using dictionary
# names = ["web", "db", "cache"]
# sizes = {}  # Empty dictionary (curly braces!)

# # for name in names:
# #     sizes[name] = len(name)  # Key is "web", Value is 3
# # print(sizes)

# #comprehension using dictionary
# sizes = {name: len(name) for name in names} ## we used key:value name : key and len(name) is value 
# print(sizes)

#comprehension using .items() and if
# counts = {"web": 250, "db": 40, "api": 180}

# busy = {name: hits for name, hits in counts.items() if hits > 100} ## gave key: value name:hits run loop name,hit in count.items() then ryn if value > 100.
# print(busy)
# # Result: {'web': 250, 'api': 180}

# #comprehension using .split()
# raw = ["web:8080", "db:5432"]

# ports = {item.split(":")[0]: int(item.split(":")[1]) for item in raw} #key:value item.split(":")[0] means key [1] means value
# #int(item.split(":")[1] for item in raw)
# print(ports)
# # Result: {'web': 8080, 'db': 5432}

# #comprehension using dictionary , if else and loop

# City = ["karachi:60", "Islamabad :100", "Lahore:120", "Multan:760"]
# talent ={item.split(":")[0]: int(item.split(":")[1]) for item in City if int(item.split(":")[1]) >= 100}
# print(talent)


##comprehension task

entries = ["web:8080", "db:5432", "cache:6379", "api:8000", "monitor:9090"]

port_map= {item.split(":")[0]: int(item.split(":")[1]) for item in entries}
#can only do .items with dictionary
high_port=[name for name,port in port_map.items() if port >= 8000]


names_str = ", ".join(high_port)
print(f"HIGH PORTS: {names_str}")
print(f"HIGH COUNT: {len(high_port)}")
print(f"DB PORT : {port_map['db']}")



