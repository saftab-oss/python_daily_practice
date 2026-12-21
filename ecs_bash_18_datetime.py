from datetime import datetime, date

now=datetime.now() #print date and time as datetime object
print(now)
today=date.today() # print just date
print(today) 

#Pass year, month, and day (and optionally hour, minute, second) to construct an exact value:
deadline = date(2026, 7, 30) #year, month and day
print(deadline)
#pass year, month, day, hour, minute,second
release = date(9, 6, 20)
print(release)

print(now.date)
print(now.year)
print(now.month)
print(now.day)
print(now.hour)
print(now.minute)
print(now.second)


# datetime.now() returns the current date and time.
# date.today() returns the current calendar date.
# datetime(y, m, d, ...) and date(y, m, d) build specific values.
# .year, .month, .day, .hour read the parts.


#strftime will put time in the file like saving backup file
#strptime will read the timestamp out of the log lune
# #%b = abbreviated month name (so for December it outputs Dec, for July it outputs Jul, etc.).

# %A = full weekday name (so for Monday it outputs Monday, for Friday it outputs Friday, etc.).
now = datetime.now()
backup_name = now.strftime("backup_%Y-%m-%d_%H-%M-%S.yaml")
print("Filename:", backup_name)

log_time = "2026-12-21 10:08:00"
parsed = datetime.strptime(log_time, "%Y-%m-%d %H:%M:%S")
print("Parsed year:", parsed.year)
print("Day of week:", parsed.strftime("%A"))
