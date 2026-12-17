#Error handling code

ports = ["80", "abc", "443"]   # 3 items to check
good = []                      # an empty list to collect the good ones

for item in ports:
    try:
        number = int(item)
        if number <1 or number > 65535:
            raise ValueError("out of range")     # try turning text into a number
        good.append(number)    # save it in the 'good' list
    except ValueError:
        print("Skipped:", item)

print("Good ones:", good)