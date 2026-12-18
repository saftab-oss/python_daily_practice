# Double quotes only: "service": "api" is valid; 'service': 'api' breaks JSON.

# No trailing commas: ["web", "public",] is fine in Python, invalid in JSON.

# No comments: # comments aren't allowed inside standard JSON files.

import json

raw = '{"service": "api", "port": 8080}'
data = json.loads(raw)
print(data["port"])     # 8080
print(type(data))    
  # <class 'dict'>

#json dump
import json

data = {"service": "api", "port": 8080}
print(json.dumps(data, indent=2, sort_keys=True))

# json.loads(text) parses a JSON string into Python objects.
# json.dumps(obj) renders Python objects into a JSON string.
# indent=2 pretty prints the output; sort_keys=True orders the keys.

# With sort_keys=True
# Python alphabetizes every dict key—enabled, port, service—so both dicts produce the exact same text:

import json

data = {"service": "api", "port": 8080, "enabled": True, "backup": None}
print(json.dumps(data, indent=2, sort_keys=True)) # sort by alphabatical order