# def greet():
#     print("Bonjour!")

# greet()

# def calculate(a,b):
#     add= a + b
#     subtract= a-b
#     multiply= a * b
#     divide = a / b
#     mode = a%b

#     return add, subtract, multiply, divide, mode

# add_res, sub_res, mul_res, div_res, mod_res= calculate(16,12)
# print(add_res)

# ## setting up function and then calling
# def sub(d,e):
#     minus = d-e
#     return minus

# minus1 = sub(10,4)
# print(minus1)


#more example using return 
# def percent(used, total):
#     return used / total * 100

# usage = percent(18, 40)
# print(usage)

# #s soon as Python hits return, the function stops and hands back the value. Any lines after it don't run. A function with no return returns the special value None


# # giving default value - if we miss to call it, it will go to default

# def connect(host, port=22): # default value
#     print("connecting to", host, "on", port)

# connect("web01", 8080) # if we missed the 8080 it will go default to port 22

#parameter written with *
# def deploy(*services): ## you can give multiple argument using * and loop will run
#     for name in services:
#         print("deploying", name)

# deploy("db-01", "db-02", "web-03")

## kwargs - **kwargs when you dont know ahead of time - 

# def profile(**data):
#     lines=[]
#     for key, value in data.items():
#         lines.append(f"Feild input - {key}: {value}")
#     return "\n".join(lines)

# user_profile=profile(name= "Syed", age= 29, education= "BSCS")
# print(user_profile)

#**kwargs using return and comprehension

# def house(**area):
#     a=[f"Info - {key}: {value}" for key,value in area.items()]
#     return "\n".join(a)


# final = house(area ="Sayreville", Number = 10)
# car_info = house(Car = "Audi", make = 2022)
# print(final)
# print(car_info)




#combining *args and **kwargs - *args always comes first
# def order_summary(*items, **details):
#     # Handle *args (tuple of items)
#     item_lines = [f"- {item}" for item in items]
    
#     # Handle **kwargs (dictionary of details)
#     detail_lines = [f"{key}: {value}" for key, value in details.items()]
    
#     # Combine both lists and join with newlines
#     all_lines = item_lines + detail_lines
#     return "\n".join(all_lines)

# receipt = order_summary("Burger", "Fries", "Shake", table=5, takeout=False)
# print(receipt)


##task

def format_status(name,healthy):
    if healthy is True:
       return (f"{name}: OK")
    else:
        return(f"{name}: DOWN")


service = { "web" : True, "db" : True, "cache" : False }
for key,value in service.items():
    print(format_status(key,value))



 

    



