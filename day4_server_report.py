# Day 4: server report from API-style data, using a dictionary
# BRACKETS:  ( ) = call a function   [ ] = look up a value by key   { } = make a dictionary OR "put a value here" in an f-string

# { } = job 1: CREATE a dictionary. Each line inside is  "key": value
server = {
    "name": "web01",              # key "name"    → value "web01"
    "ip": "10.0.1.15",            # key "ip"      → value "10.0.1.15"
    "region": "us-east-1",        # key "region"  → value "us-east-1"
    "cpu": 72.5,                  # key "cpu"     → value 72.5 (float)
    "running": True,              # key "running" → value True (bool)
    "api_token": "abc123SECRET",  # key "api_token" → a secret that came back with the data
}                                 # NOTE: there is NO "owner" key; the API left it out

# ( ) = call print. No f-string and no variables, so just plain text
print("===== Server Report =====")

# ( ) = call print | f"..." = f-string | { } = job 2: put a value here | [ ] = look up key 'name' → web01
print(f"Name   : {server['name']}")

# same pattern: ( ) print, { } put value here, [ ] look up key 'ip' → 10.0.1.15
print(f"IP     : {server['ip']}")

# same pattern: [ ] look up key 'region' → us-east-1
print(f"Region : {server['region']}")

# ( ) print | { } put value here | .get( ) = a function call (so ROUND brackets), not a lookup with [ ]
# .get('owner', 'UNASSIGNED') → 'owner' is missing, so it returns the default 'UNASSIGNED' instead of crashing
print(f"Owner  : {server.get('owner', 'UNASSIGNED')}")

# [ ] on the LEFT of = means "store into this key". 'cpu' exists → its value is REPLACED: 72.5 → 91.0
server["cpu"] = 91.0

# [ ] on the left of = again. 'status' doesn't exist yet → a NEW key is ADDED
server["status"] = "ALERT"

# ( ) print | { } put value here | [ ] look up 'cpu' → 91.0 | the % after } is just a normal character
print(f"CPU    : {server['cpu']}%")

# [ ] look up the key we just added → ALERT
print(f"Status : {server['status']}")

# ( ) print | { } put value here | 'api_token' in server → is this a KEY in the dict? True/False (no brackets needed for "in")
print(f"Has a token? {'api_token' in server}")

# del = built-in keyword, NOT a function, so NO ( ) | [ ] picks the key to delete → removes 'api_token' and its value
del server["api_token"]

# same check again → now False, because we deleted it
print(f"Has a token? {'api_token' in server}")

# ( ) print | { } put value here | len( ) = function call → counts the key/value pairs
print(f"Fields : {len(server)}")

# ( ) print | { } put value here | server.keys( ) = function → all the keys | list( ) = function → turn them into a normal [ ] list
print(f"Keys   : {list(server.keys())}")

# ( ) print | { } put value here | server with no [ ] = the WHOLE dictionary
print(f"Record : {server}")

# ( ) print, plain text
print("=========================")