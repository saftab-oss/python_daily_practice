#FileNotFoundError: the file or directory isn't there.
# KeyError: a dictionary key doesn't exist.
# ValueError: a value has the right type but a wrong content, like int("abc").
# ZeroDivisionError: you divided by zero.


#using try and except - 
# put error code in try block
# put recovery code in except block

# try:
#     config = open("/etc/app.conf") ## incorrect config
# except FileNotFoundError:
#     print("config missing, using default") ## will print the message instead of error
#If open succeeds, the except block is skipped entirely. If it raises FileNotFoundError, Python jumps straight to the except block and runs it. Either way the script keeps going instead of stopping on a traceback.

# try:
#     value =["port"]
# except KeyError:
#     value = 22

# try:
#     port = int("raw_value")
# except ValueError:
#     print("port is not a number")
# except KeyError:
#     print("port was not set")

# servers = {
#     "web": "abc"
# }

# try:
#     # 1. Try to open a file that doesn't exist
#     f = open("missing.txt")

#     # 2. Try to grab a key that isn't in the dictionary
#     raw_port = servers["db"]

#     # 3. Try to turn text into a number
#     port = int(raw_port)

#     print(f"Port is {port}")

# except FileNotFoundError:
#     print("Caught FileNotFoundError: that file does not exist.")
# except KeyError:
#     print("Caught KeyError: that key is not in the dictionary.")
# except ValueError:
#     print("Caught ValueError: that text cannot be turned into a number.")

# #since its all under one try block as soon 1st exception hit it will be throw exception text

# #below there are different try blocks and different except block

# servers = {"web": "abc"}

# try:
#     f = open("missing.txt")
# except FileNotFoundError:
#     print("1. File missing — moving on.")

# try:
#     raw_port = servers["db"]
# except KeyError:
#     print("2. Key missing — moving on.")

# try:
#     port = int(servers["web"])
# except ValueError:
#     print("3. Not a number — moving on.")


    #else - only run when try succeed
    # finally - always run

#     Raw_port_1 = "abc" # failed cannot be converted to int
#     try:
#         port2=int(Raw_port_1)
#     except ValueError:
#         print("Failed ,  not a valid port number")
#     else:
#         print(f"SUCCESS : port is {port2}")
#     finally:
#         print("DONE")


# Raw_port_2 = "8080" # passed 8080 converted to int
# try:
#         port3=int(Raw_port_2)
# except ValueError:
#         print("Failed ,  not a valid port number")
# else:
#         print(f"SUCCESS : port is {port3}")
# finally:
#         print("DONE")

#try/except is playing defense—catching errors Python throws at you. raise is blowing the whistle yourself when your code spots bad data, stopping right away instead of quietly passing junk to the next step.
Num = 7000 #raise will throw error
if Num < 1 or Num > 5000:
      raise ValueError(f"Invalid number {Num} - Must be between 1 - 5000")
print(f"Starting server on port number {Num}")



