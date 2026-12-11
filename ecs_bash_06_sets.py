# ports = {80, 443, 8080, 8080}
# print(type(ports))
# print(ports)
# ##sets do not print duplicate values
# #A set doesn't track position, so there's no first or last item and you can't index it. This fails:
# #print(ports[0]) #it does not track index error

# #making a sets from a list
# hosts = ["web-01", "web-02", "web-01"]
# unique = set(hosts)
# print(unique)
# #removed duplicate values from the list
# print(len(hosts)) ##len operator
# print("web-02" in hosts)#true
# print("web-03" in hosts)# false

# empty = set() ## it will just call sets
# print(empty)


# #union in sets - Union combines both sets into one, keeping every value once. Use the | operator or the union method:
# allowed = {"nginx", "curl", "git", "vim"}
# installed = {"nginx", "git", "htop"}

# print(allowed | installed) #{'nginx', 'git', 'curl', 'vim', 'htop'}
# #no duplicate values

# #intersection - ntersection keeps only the values present in both. Use & or the intersection method:
# print(allowed & installed) #{'nginx', 'git'}

# #difference - Difference keeps the values in the left set that aren't in the right one. Use - or the difference method. Order matters here:
# print(allowed - installed) #printed values which were present in allowed but not in installed
# print(installed - allowed) # only printed which were not present in allowed {'htop'}

#wrap the list in sets
# ips = ["10.0.0.1", "10.0.0.2", "10.0.0.1", "10.0.0.3", "10.0.0.2"]
# unique = set(ips)
# print(unique) #{'10.0.0.3', '10.0.0.2', '10.0.0.1'}

# #we can use sets with ips above converting to unique value
# print(set(ips)) #{'10.0.0.2', '10.0.0.3', '10.0.0.1'}
# print(len(set(ips))) #That single line answers questions like "how many unique client IPs hit this endpoint" or "how many distinct users appear in this log".

# #if we want the list in ordered we can use sorted
# print(sorted(set(ips))) #['10.0.0.1', '10.0.0.2', '10.0.0.3']

# clean = sorted(set(ips))
# print(clean)   # ['10.0.0.1', '10.0.0.2', '10.0.0.3']


# IPs = ["10.0.0.1", "10.0.0.2", "10.0.0.1", "10.0.0.3"]
# required_packages = ["nginx", "curl", "git", "vim"]
# installed_packages = ["nginx", "git", "htop"]
# print(f"Unique Ips: {(set(IPs))}")
# print((set(required_packages) | set(installed_packages)))
# print((set(required_packages) & set(installed_packages)))


IPs = ["10.0.0.1", "10.0.0.2", "10.0.0.1", "10.0.0.3"]
required_packages = ["nginx", "curl", "git", "vim"]
installed_packages = ["nginx", "git", "htop"]

print(f"Unique IPs: {len(set(IPs))}")
print(f"Common packages: {len(set(required_packages) & set(installed_packages))}")
print(f"Missing packages: {len(set(required_packages) - set(installed_packages))}")



