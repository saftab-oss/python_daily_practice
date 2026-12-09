# Day 7 Step 1: write your own function, then call it
# NEW: def = DEFine a function | parameters = inputs inside ( ) | return = send a result back to whoever called it

def check_cpu(cpu):                          # def = define | check_cpu = the function's NAME | (cpu) = its INPUT (a parameter) | : = block starts
    if cpu >= 90:                            # indented = the function's body. Uses the input like a normal variable
        return "CRITICAL"                    # return = stop here and send this value back
    elif cpu >= 75:
        return "WARNING"
    else:
        return "OK"
# defining it does NOTHING yet: Python just remembers it. It only runs when you CALL it below

status = check_cpu(92)                       # CALL it: ( ) = call | 92 goes into the cpu parameter | the returned value is stored in status
print(f"web01: {status}")                    # web01: CRITICAL

print(f"web02: {check_cpu(80)}")             # call it directly inside an f-string → WARNING
print(f"db01 : {check_cpu(40)}")             # same function, different input → OK
print(f"db05 : {check_cpu(99)}")