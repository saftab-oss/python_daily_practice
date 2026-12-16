from devops_utils import disk_percent , get_timestamp

# went to that file and import both functions
used =78
total =100
percent = disk_percent(used, total) # call disk_perecent function from devops_utils module
print (f"{get_timestamp()} Disk usage is at {percent}%")

if percent > 75:
    print("WARNING Disk usage above 75% threshold!")

