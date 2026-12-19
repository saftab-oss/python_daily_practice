import json
from pathlib import Path

api_response = '{"service": "payments", "port": 8080, "cpu": 0.5, "enabled": true, "replicas": 2, "tags": ["api", "internal"], "last_error": null}'

data = json.loads(api_response)
print(data)

pretty = json.dumps(data , indent=2, sort_keys=True)
print(pretty)

baseline_file = Path("Payment_baseline.json") ## just hold the file name

baseline_file.write_text(pretty) #wrote down json dumps to this file

with open(baseline_file, "r") as f:  #opening the json file now from baseline_file
    config = json.load(f)
    print(config["service"], config["tags"])

# this is dict 

#Here is the real rule that separates them: a list only accepts numbers inside [] (tags[0]). Putting a word inside [] (config["port"]) ONLY works on a dict. If config were a list, config["port"] = 443 would crash immediately with a TypeError.
config["port"] = 443
config["enabled"] = False
config["last_error"] = "timeout"
config["tags"].append("prod")
config["region"] = "us-east-1"

updated_file = Path("payment_prod.json")
with open(updated_file, "w") as f:
    json.dump(config, f, indent=2, sort_keys=True)

    






# ## =============================================================================
# # JSON + pathlib Practice Reference
# #
# # The 4 functions:
# #   json.loads(text)  -> JSON string  to Python (dict/list)   ["s" = string]
# #   json.dumps(obj)   -> Python       to JSON string          ["s" = string]
# #   json.load(f)      -> JSON file    to Python (dict/list)   [no "s" = file]
# #   json.dump(obj, f) -> Python       to JSON file            [no "s" = file]
# #
# # Type mapping (JSON <-> Python):
# #   {} object <-> dict    | [] array   <-> list       | "text" <-> str
# #   numbers   <-> int/flt | true/false <-> True/False | null   <-> None
# # =============================================================================

# import json
# from pathlib import Path

# # Raw JSON text (like a REST API response body)
# # Single quotes outside let the JSON inside keep its required double quotes
# api_response = '{"service": "payments", "port": 8080, "cpu": 0.5, "enabled": true, "replicas": 2, "tags": ["api", "internal"], "last_error": null}'

# # --- Step 1: JSON string -> Python dict (json.loads) ---
# # Converts true -> True and null -> None so normal dict/list indexing works
# data = json.loads(api_response)
# print(data)

# # --- Step 2: Python dict -> formatted JSON string (json.dumps) ---
# # indent=2 adds readable spacing; sort_keys=True sorts dict keys alphabetically
# # (keeps git diffs clean; does NOT reorder list items like "tags")
# pretty = json.dumps(data, indent=2, sort_keys=True)
# print(pretty)

# # --- Step 3: Save JSON string to disk with pathlib ---
# # Path() only stores the file address — it does NOT create files or folders
# baseline_file = Path("Payment_baseline.json")

# # write_text() creates/overwrites the file and saves the string inside
# # (No "pretty =" in front — write_text() returns the character count, not JSON)
# baseline_file.write_text(pretty)

# # --- Step 4: Read JSON file -> Python dict (json.load) ---
# # "r" is optional when reading (default mode); no quotes around baseline_file
# with open(baseline_file, "r") as f:
#     config = json.load(f)  # no "s" because f is a file object, not a string

# # Keep config[...] on BOTH keys so Python reads the dict value instead of ['tags']
# print(config["service"], config["tags"])  # payments ['api', 'internal']

# # --- Step 5: Modify dict -> write directly to a new JSON file (json.dump) ---
# # Update values in memory using regular dict and list operations
# config["port"] = 443
# config["enabled"] = False
# config["last_error"] = "timeout"
# config["tags"].append("prod")
# config["region"] = "us-east-1"

# # Path holds the new filename; "w" creates or overwrites it on disk
# updated_file = Path("payments_prod.json")
# with open(updated_file, "w") as f:
#     # Argument order: Python object FIRST, open file f SECOND
#     json.dump(config, f, indent=2, sort_keys=True)

    

