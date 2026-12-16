from helpers import usage_percent

mounts = {

    "/" : (18,30),
    "/var" :(30,60)
}

for mount,stat in mounts.items():
    used =stat[0]
    total =stat[1]
    percent = usage_percent(used,total) ## call fucntion from import
    print(f"{mount} : {percent}%")


