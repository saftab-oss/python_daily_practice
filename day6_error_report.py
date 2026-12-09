# Day 6: count 5xx errors per client IP from access-log lines
# Uses: list (Day 3), split + startswith (Day 2), dict + .get (Day 4), if (Day 5), for loop (Day 6)
# BRACKETS: ( ) = call a function | [ ] = list OR look up by position/key | { } = dictionary OR "put a value here" in an f-string

# [ ] = a list of 6 log lines (each one is a string): IP  METHOD  PATH  STATUS
log_lines = [
    "10.0.1.15 GET /login 200",
    "10.0.1.22 GET /orders 500",
    "10.0.1.15 GET /orders 503",
    "10.0.1.22 POST /orders 500",
    "10.0.1.30 GET / 200",
    "10.0.1.22 GET /orders 502",
]

errors_by_ip = {}          # { } = an EMPTY dictionary (the tally sheet). Will become  IP → error count
total_errors = 0           # one number: all errors added together

# ===== LOOP 1: go through every log line and COUNT =====
for line in log_lines:                       # each round, line = ONE log line (a string). Runs 6 times
    parts = line.split()                     # .split( ) cuts at spaces → ['10.0.1.22', 'GET', '/orders', '500']
    ip = parts[0]                            # [0] = 1st piece: the client IP (the LABEL)
    status = parts[3]                        # [3] = 4th piece: the status code, as text

    if status.startswith("5"):               # is it a server error (5xx)? Only then run the indented lines
        total_errors += 1                    # += 1 = add one to the overall total

        current = errors_by_ip.get(ip, 0)    # .get( ) = this IP's count so far, or 0 if the IP isn't on the sheet yet
        new = current + 1                    # add one tally mark to THIS IP's count (not to the IP itself)
        errors_by_ip[ip] = new               # [ ] on the left of = → save the new count under this IP's label

# ===== after loop 1 (NOT indented): runs once =====
print("===== 5xx errors per client =====")
print(f"Total lines : {len(log_lines)}")     # len( ) = how many log lines in the list → 6
print(f"Total 5xx   : {total_errors}")       # { } = put the total here → 4

# ===== LOOP 2: go through the RESULTS and print one line per IP =====
for ip in errors_by_ip:                      # looping over a dictionary gives its KEYS (the IPs), one per round
    count = errors_by_ip[ip]                 # [ ] look up that IP's count
    print(f"{ip} → {count} errors")          # { } put the IP and its count into the text