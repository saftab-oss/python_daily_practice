# Day 5: health check for ONE server, using if / elif / else, and, or, not
# BRACKETS:  ( ) = call a function   [ ] = look up by key   { } = make a dictionary OR "put a value here" in an f-string

# { } = create a dictionary: data as it might come from a monitoring API
server = {
    "name": "web01",              # key "name" → "web01"
    "state": "stopped",           # "running" or "stopped"
    "cpu": 87.0,                  # CPU %
    "disk_free": 12,              # free disk %
    "last_status": "503",         # last HTTP status code, as TEXT (like a log line)
}

cpu_warn = 75                     # thresholds: WARNING at 75% CPU
cpu_crit = 90                     # CRITICAL at 90%
disk_min = 10                     # alert when free disk is below 10%

# [ ] look up "state" | == compares → True/False | stored in a bool variable
is_running = server["state"] == "running"

# ( ) print | f-string | { } put value here | [ ] look up "name"
print(f"===== Health check: {server['name']} =====")

# ---- 1. is it running at all? if not, nothing else matters ----
if not is_running:                                        # not flips it: runs only when is_running is False
    print("CRITICAL: server is DOWN")                     # indented = inside the if
else:                                                     # it IS running, so check the details
    print("State : running")

    # ---- 2. CPU level: strictest check FIRST ----
    if server["cpu"] >= cpu_crit:                         # [ ] look up "cpu" | >= greater than or equal
        print(f"CPU   : CRITICAL ({server['cpu']}%)")
    elif server["cpu"] >= cpu_warn:                       # elif = only checked if the line above was False. 87 >= 75 → True
        print(f"CPU   : WARNING ({server['cpu']}%)")
    else:
        print(f"CPU   : OK ({server['cpu']}%)")

    # ---- 3. disk ----
    if server["disk_free"] < disk_min:                    # < less than. 12 < 10 → False
        print(f"Disk  : LOW ({server['disk_free']}% free)")
    else:
        print(f"Disk  : OK ({server['disk_free']}% free)")

    # ---- 4. HTTP status: .startswith( ) is a function → gives True/False ----
    if server["last_status"].startswith("5"):             # any 5xx = server side error. "503" → True
        print(f"HTTP  : ERROR ({server['last_status']})")
    else:
        print(f"HTTP  : OK ({server['last_status']})")

    # ---- 5. combined rule: and = BOTH must be True ----
    if server["cpu"] >= cpu_warn and server["last_status"].startswith("5"):
        print("Note  : high CPU + 5xx errors together → app is likely overloaded")

print("===== check finished =====")                      # NOT indented = always runs