import datetime

def disk_percent(user_gb, total_gb):
    return round(user_gb / total_gb * 100 , 1) # 1 means rounf to 1 decimal place

def get_timestamp():
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")