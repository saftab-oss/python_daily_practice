import yaml
# 1. Start with a Python dictionary (like a service config)
app_config = {
    "service": "payment-api",
    "port": 8080,
    "enabled": True,
    "tags": ["backend", "production"]
}

#sort_keys=False is a nice bonus flag that keeps your dictionary keys in the exact order you wrote them (otherwise PyYAML sorts them alphabetically)
with open("app.yaml", "w") as f: #writing to app.yaml file
    yaml.safe_dump(app_config, f, sort_keys=False)

print("wrote app.yaml!")

with open("app.yaml") as f:  #reading from the yaml
    #store this into a variable so I can print it
    loaded_file = yaml.safe_load(f)

print("Loaded port :", loaded_file["port"] )
print("Loaded Tags: ", loaded_file["tags"][0])

#append

loaded_file["port"] = 9090
loaded_file["tags"].append("v2")

with open("app.yaml", "w") as f:
    yaml.safe_dump(loaded_file,f, sort_keys=False)

print("updated app yaml")

with open("app.yaml") as f:
    updated_yaml = yaml.safe_load(f)

print("Updated port : ", updated_yaml["port"])
print("updated tags: ", updated_yaml["tags"][2])