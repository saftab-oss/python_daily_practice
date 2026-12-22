# import re

# text = "error 404 on server 12"

# match = re.search(r"\d+\d+", text)
# if match:
#     print (match.group())

# import re

# logs = [

#     "INFO: starting nginx version 1.24",
#     "INFO: health check passed",
#     "WARN: upgrading redis to 7.2 right now",
#     "INFO: all systems normal",
# ]

# for line in logs:
#     match = re.search(r"\d+\.\d+", line)
#     if match:
#         print("Found version", match.group())
#     else:
#         print("No versions found!")

import re  # Loads Python's built-in regular expression module

# Creates a list of sample server log lines to scan
# logs = [
#     "INFO: starting nginx version 1.24",  # Line 1: contains version 1.24
#     "INFO: health check passed",  # Line 2: no version number here
#     "WARN: upgrading redis to 7.2 right now",  # Line 3: contains version 7.2
#     "INFO: all systems normal",  # Line 4: no version number here
# ]  # Closes the logs list

# for line in logs:  # Loops through the list one log line at a time
#     match = re.search(r"\d+\.\d+", line)  # Searches the line for: digits (\d+), literal dot (\.), digits (\d+); r"" keeps backslashes raw
#     if match:  # Checks if a match was found (not None) so calling .group() won't crash the script
#         print("Found version", match.group())  # Opens the match object and prints the exact version text that matched
#     else:  # Runs when re.search() returned None (no version pattern found in this line)
#         print("No versions found!")  # Prints a safe fallback message instead of crashing[cite: 5]

#re.findall() - grabs all the searchable variable in the given text


# re.search returns the first match anywhere, or None.
# re.match only matches at the start of the string.
# re.findall returns a list of all matches.

# line = "200 OK: 3 errors, 12 warnings, 5 retries"

# march = re.match(r"\d+", line)
# if march:
#     print(march.group()) #result 200

# ray = re.search(r"\d+", line)
# if ray:
#     print(ray.group()) #result 200

# dal = re.findall(r"\d+", line)
# print(dal) #result ['200', '3', '12', '5']
''

# #re.match() starts at index 0 (the very first character). If the pattern matches right there at the beginning—whether your pattern is looking for digits, letters, or a whole word—it returns that match. If it doesn't match right at character 0, it immediately stops and returns None.

# re.search() scans the entire string from left to right and returns the first match it finds, no matter where it is hiding in the line (or None if it never finds it).

# (And just to keep it super clear: it only grabs "numbers" right now because we've been using r"\d+". If you changed the pattern to r"ERROR", re.match and re.search would look for the word "ERROR" using the exact same rules.)
# re.findall() scans the entire string from start to finish and grabs every single match it finds, putting them all into a regular Python list.

# log = "ERROR: user=admin code=503 endpoint=/login"

# match = re.search(r"code=(\d+)", log)
# if match:
#     print(match.group(0))
#     print(match.group(1))

#     You want only the error code (503), NOT the server number (12).

# If you just search for r"\d+", Python grabs 12 (the wrong number!).

# So you tell Python: "Look for the word code= first, then grab the number right after it:" r"code=\d+".

# Now Python finds code=503. That's great—it found the right spot!

# One tiny problem: you don't want the letters code=, you just want 503.

# So you put parentheses () around the part you actually want to keep: r"code=(\d+)".

# That's literally all () is.

# match.group(0) = everything it matched ("code=503")

# match.group(1) = just what's inside the () ("503")

# log = "server=12 code=503"

# gal = re.search(r"server=(\d+)",log)
# if gal:
#     print(gal.group(1))
#     print(gal.group(0))


# .groups() (all boxes at once): Returns every captured group as a tuple so you can unpack them in one line, like major, minor = match.groups().

# Named groups (?P<name>...): Same exact box idea, just with a label so you can write match.group("server") instead of counting group(1), group(2), etc.

# Groups inside re.findall(): When you put () inside a findall pattern, it automatically drops the junk and returns just the captured pieces (like [('server', '12'), ('code', '503')]).

# log = "server=12 code=503"

# # 1. Named group
# m = re.search(r"server=(?P<srv>\d+)", log) #name tag
# if m:
#     print(m.group("srv"))       # 12

# # 2. .groups() with two boxes
# m2 = re.search(r"server=(\d+) code=(\d+)", log) #groups with 2 boxes
# if m2:
#     print(m2.groups())          # ('12', '503')

# # 3. findall with groups 
# print(re.findall(r"(\w+)=(\d+)", log))  # [('server', '12'), ('code', '503')]


# #\S+ (capital S) — anything that isn't a space (great for dates, timestamps, URLs, or IPs that contain dashes, colons, or dots). So \S+ \S+ grabs 2026-07-24 08:18:44 cleanly.

# .* — "skip whatever is in the middle." It acts like a wildcard bridge so you don't have to write patterns for fields you don't care about (like user=bob action=checkout).

# \b — word boundary (like an invisible fence). r"\bERROR\b" matches ERROR, but ignores ERRORS or MYERROR.

logs = [
    "2026-07-24 08:18:44 ERROR user=bob action=checkout status=500",
    "2026-07-24 08:19:02 INFO user=alice action=login status=200",
    "2026-07-24 08:20:15 WARN user=bob action=ERRORS_CHECK status=404",
    "2026-07-24 08:21:00 ERROR user=charlie action=payment status=503",
]

error = 0

pattern = r"(?P<time>\S+ \S+) (?P<level>\w+) .* status=(?P<status>\d+)"
# piece-by-piece breakdown
# (?P<time>\S+ \S+) → grabs 2026-07-24 08:18:44

# \S+ (capital S) means "one or more non-space characters."

# So \S+ \S+ means: grab a chunk of text with no spaces (2026-07-24), a single space, then another chunk with no spaces (08:18:44).

# (?P<time>...) puts a box around it named "time".

# (?P<level>\w+) → grabs ERROR

# \w+ means "one or more word characters" (letters, numbers, underscores).

# (?P<level>...) puts a box around it named "level".

# .* → skips user=bob action=checkout

# . means "any character" and * means "zero or more of them."

# Together, .* just means: "skip whatever is sitting in the middle until you see status=." No parentheses, so we don't save it.

# status=(?P<status>\d+) → grabs 500

# status= finds the exact text status= as the anchor/address.

# (?P<status>\d+) puts a box around the digits right after it (500) and names that box "status".

for log in logs:
    m= re.search(pattern,log)
    if m:
        print(m.group("level"), m.group("status"))