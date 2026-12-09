# Day 6 Step 2: loop over a LIST of DICTIONARIES and check each one with if
# BRACKETS: [ ] around the whole thing = a list | { } = one dictionary per server | [ ] after a variable = look up a key

# [ ] = a list ... each item inside is a { } dictionary — exactly the shape of JSON from an API
servers = [
    {"name": "web01", "cpu": 45, "state": "running"},     # item [0]
    {"name": "web02", "cpu": 92, "state": "running"},     # item [1]
    {"name": "db01",  "cpu": 30, "state": "stopped"},     # item [2]
    {"name": "web03", "cpu": 78, "state": "running"},     # item [3]
]

problems = 0                                   # a counter, starts at 0. Like PROBLEMS=0 in your Bash scripts

for server in servers:                         # each round, server = ONE whole dictionary, e.g. {"name": "web01", ...}
    name = server["name"]                      # [ ] look up "name" in THIS round's dictionary

    if server["state"] != "running":           # != means "not equal". "stopped" != "running" → True
        print(f"{name}: DOWN")
        problems += 1                          # += 1 = add 1 to the counter (same as problems = problems + 1)
    elif server["cpu"] >= 90:                  # only checked if the server is running
        print(f"{name}: CRITICAL CPU {server['cpu']}%")
        problems += 1
    elif server["cpu"] >= 75:
        print(f"{name}: WARNING CPU {server['cpu']}%")
        problems += 1
    else:
        print(f"{name}: OK ({server['cpu']}%)")
    print(f"Checked {len(servers)} servers, {problems} with problems")