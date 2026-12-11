# only tuples uses () and its immutable
# sets uses {}
# dictionary {:} key:value 
#[] list are mutable


# dic has key:value seperate by a colon :
# config = {"app": "billing", "port": 8080, "debug": False}
# print(type(config))

# print(config)

# server = {
#     "hostname": "web-01",
#     "ports": [80, 443],
#     "healthy": True,
# }

# #each key has to be unique else it will give you the last store value

# d = {"port": 80, "port": 8080}
# print(d) #{'port': 8080}

# config = {"app": "billing", "port": 8080}
# print(config["app"])    # billing
# print(config["port"])   # 8080
# #if there is no key it will print the error

# #user get command with dictionary
# #get looks up a key but returns None instead of raising when the key is missing. Pass a second argument to choose your own fallback:

# print(config.get("region" , "unset")) ##will print unset since I dont have region key
# print(config.get("app"))
# print(config.get("port",80))  ## will print 8080 but if it was not present it will print 80
# #billing
# #8080
# print(config.get("Data","Not yet")) ## it printed not yet since I dont have data key yet

# ## updating the key and adding key
# config["port"] = 3389
# config["region"] = "US-East-02"
# config["Data"] = "Encrypted"

# print(config) ##{'app': 'billing', 'port': 3389, 'region': 'US-East-02', 'Data': 'Encrypted'} 

# #removing key uing pop
# removed = config.pop("region")
# print(removed)
# print(config) #{'app': 'billing', 'port': 3389, 'Data': 'Encrypted'}


#using list and dict combine to get the key and value in seperate lines - also config.items return tuples
# Company = {"Founded" : 2002, "CEO" : "Tom"}
# print(list(Company.keys()))  #['Founded', 'CEO']
# print(list(Company.values())) #[2002, 'Tom']
# print(list(Company.items()))  #[('Founded', 2002), ('CEO', 'Tom')]
# #keys gives you all the keys, values gives you all the values, and items gives you each key-value pair together:

# #using IN - #The in operator checks whether a key is present, returning True or False. It looks at keys, not values:
# #it return true or false
# print("CEO" in Company)
# print("Founder" in Company)
# print("Job" in Company)
# #True
#False
#False
# Company = {"Founded": 2002, "CEO": "Tom"}

# # Safe check with 'in' before using square brackets []
# if "CEO" in Company:
#     print(f"CEO is {Company['CEO']}")
# else:
#     print("CEO not listed")

# if "Founder" in Company:
#     print(f"Founder is {Company['Founder']}")
# else:
#     print("Founder key is missing (avoided KeyError!)")




# #checking len
# print(len(Company))
# #2

config = {"app" : "billing", "port" :8080, "debug" : False}
config["port"] = 9090
config["region"] = "us-east-1"
print(f"app : {config['app']}")
print(f"port : {config['port']}")
print(f"region :{config['region']}")

