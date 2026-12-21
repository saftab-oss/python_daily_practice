import yaml

# #Outer box (data) is a dictionary with one key: 'services'.

# Inside data['services'] is a list [ ... ] containing 3 smaller dictionaries.

# Each small dictionary has the same two keys: 'name' and 'replicas'.import yaml

with open("deploy.yaml") as f:
    data = yaml.safe_load(f)

summary ={} #store dict

for svc in data["services"]:

 summary[svc["name"]] = svc["replicas"]  #print svc[key][name] and then key[replica]

print(summary)


with open("replicas.yaml", "w") as f:
   yaml.safe_dump(summary,f,sort_keys=False)

   