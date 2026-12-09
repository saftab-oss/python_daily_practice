# Day 1: server status report using variables, types and f-strings

server_name = "web01"          # str: the server's name
ip_address = "10.0.1.15"       # str: IPs are text, because of the dots
port = 80                      # int: whole number
cpu_usage = 72.5               # float: decimal number
memory_used_gb = 3.2           # float
memory_total_gb = 8            # int
is_running = True              # bool: True or False

memory_free_gb = memory_total_gb - memory_used_gb    # math with numbers

print("===== Server Report =====")
print(f"Server : {server_name} ({ip_address})")
print(f"Port   : {port}")
print(f"Status : {'UP' if is_running else 'DOWN'}")
print(f"CPU    : {cpu_usage}%")
print(f"Memory : {memory_used_gb} GB used / {memory_total_gb} GB total")
print(f"Free   : {memory_free_gb} GB")
print("=========================")  