# Day 5 Step 2: elif for several levels, and/or/not to combine conditions
# NEW: elif = "else if": check another condition | and / or / not = combine True/False values

cpu = 85                                      # CPU usage %
disk_free = 8                                 # free disk space %
status = "500"                                # HTTP status code as TEXT (like it comes from a log line)

# ---- several levels: Python checks from the TOP and runs ONLY the first block whose condition is True ----
if cpu >= 90:                                 # first check: 90 or more?
    print(f"CRITICAL: CPU {cpu}%")
elif cpu >= 75:                               # elif = only checked if the line above was False. 85 >= 75 → True, so this runs
    print(f"WARNING: CPU {cpu}%")
else:                                         # nothing above was True
    print(f"OK: CPU {cpu}%")

# ---- and = BOTH must be True ----
if cpu >= 75 and disk_free < 10:              # 85 >= 75 is True AND 8 < 10 is True → True
    print("ALERT: high CPU AND low disk on the same server")

# ---- or = AT LEAST ONE must be True ----
if status == "500" or status == "503":        # == compares text. "500" == "500" → True, so the whole thing is True
    print(f"Server error: HTTP {status}")

# ---- startswith from Day 2 gives True/False, so it works as a condition ----
if status.startswith("5"):                    # any 5xx code
    print("5xx family: server side problem")

# ---- not = flip True ↔ False ----
is_running = False
if not is_running:                            # is_running is False → not False = True, so this runs
    print("Service is DOWN")