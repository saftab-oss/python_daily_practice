from datetime import datetime, timedelta

start = datetime(2026,3,1)
end = datetime(2026,3,8) # 8-1 = 7 days gap

gap = end - start
print(gap.days)


today = datetime.now()
yesterday = today - timedelta(days=1)
# # What happened? We took today and subtracted 1 day using timedelta(days=1).

# Think of timedelta(days=1) as literally saying "1 day" in Python. You can't do today - 1, so you have to write today - timedelta(days=1).
print("Today: , ", today.strftime("%Y-%m-%d"))
print("yesterday: ,", yesterday.strftime("%Y-%m-%d"))

#checking deadline

today=datetime.now()
deadline = today + timedelta(days=-2) # 30 days from now

if today < deadline:
    print("You still got time")
else:
    print("time over")
