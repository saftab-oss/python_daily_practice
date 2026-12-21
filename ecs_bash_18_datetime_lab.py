from datetime import datetime, timedelta

start_str = "2026-03-01 09:30:00"
check_str = "2026-03-08 15:45:00"

start = datetime.strptime(start_str, "%Y-%m-%d %H:%M:%S")
check = datetime.strptime(check_str,"%Y-%m-%d %H:%M:%S" )


gap = check - start
days_up = gap.days

start_formatted = start.strftime("%d %b %Y") #%b means month name %m means month number


with open("days-up.txt", "w") as f:
    f.write(str(days_up))


with open("start-formatted.txt", "w") as f:
    f.write(start_formatted)

