##Tuples - you cannot change them tuples uses () instead of []

# server = ("web-01", "10.0.0.5", 8080)
# print(server[0])    # web-01
# print(server[-1])   # 8080

#you cannot change tuples
# server[1] = "10.0.0.1"
# print(server)

##A single value in parentheses is not a tuple, it's just that value. The comma is what makes a tuple, so a one-item tuple needs a trailing comma:
# one_tuple = ("web-01",)
# print(type(one_tuple))

## in list you can append while in tuples you cannot

# Data = ["gmail", "outlook"]
# Data.append("hotmail")
# print(Data)

#in tuples you cannot  change
#AttributeError: 'tuple' object has no attribute 'append'
# DataDog = ("prometheus", "Grafana")
# DataDog.append("Argo")
# print(DataDog)

#Use a tuple when the collection represents one thing made of a fixed set of parts, and changing any part would make it a different thing. A server's (hostname, ip, port) is a good example: 

#tuples unpacking
# Digital = ("web02", "135.67.13.55", "3389")
# hostname , ip , port = Digital
# print(hostname)
# print(ip)
# print(port)
# print(Digital[0], Digital[1], Digital[2])

#swapping value

# a, b = 1, 2
# a, b = b, a
# print(a, b)   # 2 1

server= ("web-01", "10.0.0.5", "8080")
hostname , IP, port = server
print(hostname)
print(IP)
print(port)
print(f" Hostname : {hostname}")
print(f"{hostname} Listens on {IP}:{port}")


server= ("web-01", "10.0.0.5", 8080)
hostname , IP, port = server
print(f"Host: {hostname}")
print(f"Host:{hostname} listens on {IP}:{port}")
