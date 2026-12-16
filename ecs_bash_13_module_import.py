# import os #import the module #A module is a file of Python code that someone else wrote, full of functions and values you can use. 
# print(os.getcwd) ##function build inside os get current directory


#we can also import something from OS


from os import getcwd # just importing getcdw from os

print(getcwd())

#using as - as renames what you import, usually to shorten a long module name or avoid a clash:
import subprocess as sp #renamed #sub process opened linux terminal in python
result = sp.run(["df", "-h"], capture_output = True, text = True) #capture_true is default keyword
for line in result.stdout.splitlines(): ## stdout is default keyword for module
    if "/dev/" in line:
        print(line)

# #import module loads a module, used through the module. prefix.
# from module import name pulls one name in without the prefix.
# import module as alias renames it.

#os: talk to the operating system
import os

print(os.environ.get("HOME"))

# #os — Talking to the Linux Environment & Secrets
# os.getcwd(): Stands for "get current working directory" (the Python equivalent of running pwd in your terminal). Super useful when a cron job runs your script from / and you need to check where it's executing.

# os.environ.get("HOME"): Reads Linux environment variables (export API_KEY=...).

# Real-world DevOps rule: You never hardcode AWS keys, database passwords, or Slack webhook URLs in your Python code. Instead, you store them as environment variables on the server/CI runner and pull them in safely with os.environ.get("SLACK_WEBHOOK_URL"). (Using .get() is safer than os.environ["KEY"] because .get() returns None instead of crashing if the variable is missing.)
#In production, secrets and environment names live in Linux environment variables rather than hardcoded in scripts.
import os
current_dir = os.getcwd()
env = os.environ.get("DEPLOY_ENV", "staging")
user = os.environ.get("USER")

print(f"RUNNING in : {current_dir}")
print(f"target env : {env} (triggered ny {user})")


#sys: the interpreter and its arguments


# sys.argv[0] is the script name; sys.argv[1] is the first argument passed


import sys

# sys.argv[0] is the script name; sys.argv[1] is the first argument passed
if len(sys.argv) < 2:
    print("Usage: python3 script.py <service_name>")
    sys.exit(1)  # Tell Linux/CI pipeline the script failed

service_name = sys.argv[1]
print(f"Auditing service: {service_name}")
sys.exit(0)      # Tell Linux/CI pipeline everything succeeded

# sys — Command-Line Arguments & Exit Codes
# sys.argv: A Python list containing every word typed in the terminal when launching your script.

# For example, if you run python3 deploy.py prod v2.1, then sys.argv is ["deploy.py", "prod", "v2.1"]. (sys.argv[0] is always the script's own filename; sys.argv[1] is "prod".)

# sys.exit(1): While your snippet shows sys.version, the #1 sys function you'll use in DevOps is sys.exit(0) (success) vs sys.exit(1) (failure)—that's how Jenkins, GitHub Actions, or Kubernetes knows whether your script passed or failed.


import sys

print(sys.argv)
print(sys.version)

#JSON

# #JSON - The json module converts between JSON text and Python dicts and lists, the format APIs and config files use everywhere:
# #henever your Python script talks to the outside world—whether it's an AWS CLI command (aws ec2 describe-instances), Kubernetes (kubectl get pods -o json), a REST API, or a Slack webhook—they don't send Python dictionaries over the network. They send raw JSON text strings (which look like dictionaries wrapped in quotes).

# Incoming (json.loads — "load string"): Takes raw JSON text coming into your script and converts it into a real Python dictionary/list so you can loop over it and grab keys like data["status"].

# Outgoing (json.dumps — "dump string"): Takes a Python dictionary you built and converts it back into a valid JSON text string so you can send it out to an API or Slack webhook.

# Load Python's built-in json module to convert between raw JSON text and Python dicts/lists
import json

# Simulate raw JSON text arriving from a Kubernetes CLI command or monitoring API (notice the outer single quotes making it a string)
raw_text = '{"pod": "auth-api", "restarts": 4}'

# Convert that raw JSON string into a real Python dictionary so we can look up keys by name
pod_info = json.loads(raw_text)

# Look up the value stored under the "restarts" key (which is 4) and check if it is greater than 3
if pod_info["restarts"] > 3:
    # Build a new Python dictionary with a "text" key, using an f-string to plug in pod_info['pod'] ("auth-api") and pod_info['restarts'] (4)
    alert_payload = {"text": f"Alert: {pod_info['pod']} restarted {pod_info['restarts']} times!"}
    
    # Convert our Python dictionary back into a raw JSON string so it's ready to send over HTTP to Slack/Teams
    json_to_send = json.dumps(alert_payload)
    
    # Print the final outgoing JSON string to the terminal
    print(json_to_send)

#DATETIME

# Load Python's built-in datetime module for working with dates, clocks, and time math
import datetime

# Grab the exact current date and time from your Linux system clock
now = datetime.datetime.now()

# Format that timestamp into a clean string ("2026-12-16_11-00") safe for Linux filenames (no spaces or colons)
filename = f"nginx_logs_{now.strftime('%Y-%m-%d_%H-%M')}.tar.gz"
print("Creating archive:", filename)

# Subtract 30 days from today using timedelta to find the exact cutoff date for old log cleanup
cutoff_date = now - datetime.timedelta(days=30)

# Format the cutoff date cleanly and print it
print("Delete logs older than:", cutoff_date.strftime("%Y-%m-%d"))

#(Quick memory trick for .strftime(...): it stands for "string format time"—it turns a Python clock object into a formatted string using %Y for 4-digit year, %m for month, and %d for day.)

#combining 
import os
import sys
import json
import datetime

# 1. SYS: Make sure the user typed an app name when running the script
# Example: python3 deploy_report.py billing-api
if len(sys.argv) < 2:
    print("Usage: python3 deploy_report.py <app_name>")
    sys.exit(1)  # Stop immediately with failure code 1

app_name = sys.argv[1]  # Grab the app name passed in the terminal

# 2. OS: Read machine details & environment variables safely
operator = os.environ.get("USER", "unknown")        # Your Linux username
env = os.environ.get("APP_ENV", "production")       # Falls back to 'production' if not set
current_folder = os.getcwd()                        # Folder where the script was launched

# 3. DATETIME: Grab the current time, format it, and calculate a 7-day rollback window
now = datetime.datetime.now()
timestamp = now.strftime("%Y-%m-%d %H:%M:%S")
report_filename = f"{app_name}_deploy_{now.strftime('%Y-%m-%d_%H-%M')}.json"
rollback_deadline = (now + datetime.timedelta(days=7)).strftime("%Y-%m-%d")

# 4. JSON: Parse raw status text coming from an API, then build our final JSON report
raw_api_status = '{"healthy": true, "replicas": 3}'
api_data = json.loads(raw_api_status)  # Convert raw text -> Python dict

# Combine all data from sys, os, datetime, and json into one clean dictionary
final_report = {
    "app": app_name,
    "environment": env,
    "deployed_by": operator,
    "working_dir": current_folder,
    "deployed_at": timestamp,
    "rollback_expires": rollback_deadline,
    "report_file": report_filename,
    "healthy": api_data["healthy"],
    "replicas": api_data["replicas"]
}

# Convert the Python dictionary into a nicely formatted JSON string and print it
print(json.dumps(final_report, indent=2))

# Tell Linux/CI that everything succeeded
sys.exit(0)





#3 : EC2 INFO SCRIPT
import os
import sys
import subprocess
import json
import datetime

# 1. SYS: Accept an optional AWS region from the terminal (e.g., python3 ec2_audit.py us-west-2)
# If none is passed, check the AWS_DEFAULT_REGION env var, or fall back to "us-east-1"
if len(sys.argv) > 1:
    region = sys.argv[1]
else:
    region = os.environ.get("AWS_DEFAULT_REGION", "us-east-1")

# 2. SUBPROCESS: Run the real AWS CLI command to get all EC2 instances as JSON
cmd = ["aws", "ec2", "describe-instances", "--region", region, "--output", "json"]
result = subprocess.run(cmd, capture_output=True, text=True)

# If the AWS CLI fails (e.g., bad credentials or not installed), print error and exit with 1
if result.returncode != 0:
    print(f"ERROR running AWS CLI: {result.stderr.strip()}")
    sys.exit(1)

# 3. JSON: Parse the huge raw JSON string from AWS into a Python dictionary
raw_data = json.loads(result.stdout)

# 4. EXTRACT: Loop through AWS's nested Reservations -> Instances structure
instances_summary = []

for reservation in raw_data.get("Reservations", []):
    for inst in reservation.get("Instances", []):
        # Find the "Name" tag if one exists
        name_tag = "unnamed"
        for tag in inst.get("Tags", []):
            if tag["Key"] == "Name":
                name_tag = tag["Value"]

        # Build a clean dictionary for each EC2 server
        instances_summary.append({
            "name": name_tag,
            "instance_id": inst.get("InstanceId"),
            "state": inst.get("State", {}).get("Name"),
            "type": inst.get("InstanceType"),
            "public_ip": inst.get("PublicIpAddress", "no-public-ip")
        })

# 5. DATETIME + JSON: Package everything into a final timestamped report
final_report = {
    "audited_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "region": region,
    "total_instances": len(instances_summary),
    "instances": instances_summary
}

print(json.dumps(final_report, indent=2))
sys.exit(0)


