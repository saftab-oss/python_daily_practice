
# ## Lab 1: Server Disk Space Health Check
# # Uses a default threshold parameter (80%) and returns alert status strings.

# def check_disk(hostname, user_percent, threshold=80):
#     if user_percent >=90:
#         return(f"CRITICAL {hostname} : DISK at {user_percent}")
#     elif user_percent >= threshold:
#         return (f"WARNING {hostname}: DISK at {user_percent}")
#     else:
#         return (f"OK {hostname} : DISK at {user_percent}")
    


    
# servers = {"web-01": 45, "web-02":82, "db-01": 75, "cache-01": 94}
# for key,value in servers.items():
#     print(check_disk(key,value))



# #Lab 2 : 

# def build_deploy_cmd(service, *flags, **env_vars):
#     flag_list=[f"--{flag}" for flag in flags]
#     env_list=[f"-- env {key}={value}" for key, value in env_vars.items()]

    
#     all_parts = [f"deploy {service}"] + flag_list + env_list
#     return " ".join(all_parts)


# # print(build_deploy_cmd("api", "dry-run", "force", region="us-east-1", replicas=3))



# #Lab 3
# def get_error_logs(log_lines, level= "ERROR"):
#     errors=[]
#     for log in log_lines:
#         if level in log:
#          errors.append(log)
#     return errors


# # now create sample data before calling a function
# logs = [
#     "2026-12-15 10:01:12 INFO User login succeeded",
#     "2026-12-15 10:02:45 ERROR Database connection timed out",
#     "2026-12-15 10:03:10 WARN High memory usage on worker-02",
#     "2026-12-15 10:04:01 ERROR Failed to reach payment gateway",
#     "2026-12-15 10:05:33 INFO Healthcheck passed"
# ]

# # now create new variable and call the function
# found_error = get_error_logs(logs)
# print(f"The Length of error which were found in the file are :  {len(found_error)}")
# #{ } use to put actual value nd len function to count the length
# #now lets print the error 

# for err in found_error: # will go over loop and will print in a better way
#    print(err)

#Lab 4


def find_unhealthy_services(services):
 unhealthy=[]
 for key,value in services.items():
  if value != "running":
   unhealthy.append(f"ALERT : {key} is {value}") # if service is not running append/add it in our empty list
 return unhealthy

# lets give it data set before calling the function
fleet_services = {
    "nginx": "running",
    "postgres": "stopped",
    "redis": "running",
    "worker-queue": "degraded",
    "prometheus": "running"
}

status_check = find_unhealthy_services(fleet_services) #calling the function
print(F"The number of services which are down : {len(status_check)}") # {} check the length

for ser in status_check: # run a loop to print services which are not running
 print(ser)


 

