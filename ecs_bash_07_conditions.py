# cpu = 92
# if cpu > 90:
#     print("CPU is critical")

# print(5>3) ##checking condition


# cost = 560
# compare = cost > 500
# print(compare)

#and operator - both sides has to be true
# cpu = 85
# memory = 92
# if cpu > 80 and memory > 90:
#     print("both under pressure")

# if cpu > 90 or memory > 90:
#     print("something is critical")


# #not turns true into false and false into true. It reads well in front of a single test:
# healthy = False
# if not healthy:
#     print("investigate")

# env = "Testing"
# cpu = 75
# disk = 99

# if (env == "prod" and cpu > 80) or disk > 95:
#     print("alert")
    #combining multiple condition
    #Python stops evaluating as soon as the answer is decided. With and, if the left side is false, the right side is never checked.
# servers = []
# if not servers:
#      print("no servers to check")

# #none value - not set yet
# alert_email = "tesla123@gmail.com"
# if not alert_email:
#     print("alert email is not configured")
# else:
#     print(f"Your email is as follows : {alert_email}")


cpu_percent = 82
memory_percent = 55
disk_percent = 91
alert_email = ""

if cpu_percent >=90:
 cpu_status = "CRITICAL"
elif cpu_percent >=70 and cpu_percent < 90:
 cpu_status = "WARNING"
else:
 cpu_status = "OK"

print(f"CPU: {cpu_status}")

if memory_percent >=90:
 memory_status = "CRITICAL"
elif memory_percent >=70 and memory_percent <90:
 memory_status = "WARNING"
else:
 memory_status = "OK"

print(f"MEMORY: {memory_status}")

if disk_percent >=90:
  disk_status = "CRITICAL"
elif disk_percent >=70 and disk_percent < 90:
  disk_status = "WARNING"
else:
  disk_status = "OK"
print(f"DISK: {disk_status}")

if cpu_status == "CRITICAL" or memory_status == "CRITICAL" or disk_status == "CRITICAL":
    overall_status = "CRITICAL"
elif cpu_status == "WARNING" or memory_status == "WARNING" or disk_status == "WARNING":
    overall_status = "WARNING"
else:
    overall_status = "OK"

print(f"OVERALL: {overall_status}")


if alert_email == "":
 print("ALERT EMAIL: MISSING")


