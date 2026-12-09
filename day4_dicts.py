# Day 4 Step 1: create a dictionary and read values from it

server = {                      # { } creates a dictionary
    "name": "web01",            # "name" is the KEY, "web01" is the VALUE. A colon : connects them
    "ip": "10.0.1.15",          # each key: value pair is separated by a comma
    "port": 80,                 # values can be any type: str, int, float, bool...
    "cpu": 72.5,
    "running": True,
}

print(server)                   # the whole dictionary
print(server["name"])           # ["name"] = get the value for the key "name": web01
print(server["port"])           # 80
print(len(server))              # len() = how many key: value pairs: 5