# practice for enumurate feature in loops

pods = ["eastus", "westus2", "centralus"]

for number, pod in enumerate(pods):
    print(f"Index: {number}, Region : {pod}") 
    ##we got number variable for index and pod variable for list of pod. enumurate Get a numbered list + the item at the same time


## practice for break in python

ip_addr = ["192.168.0.1","192.168.0.2","192.168.0.3","192.168.0.4","192.168.0.5"]
for ip in ip_addr:
    if ip == "192.168.0.5":
        print("Rouge IP detected")
        break

    print(f"Scanned IP : {ip}")
    ## breaks run the loop store ip_addr in IP variable then it runs ip == 192.16.0.5 then print that ip and then print that ip
    #last print line run first until it detect the ip and then break will stop


    ## practice continue feature

BMI = ["name", "age", "height", "Weight"]
for data in BMI:
 if data == "age":
    continue
 print(f"Data : {data}")


# prac break and continue in one
subnets = ["10.0.1.0/24", "10.0.2.0/24", "10.0.3.0/24", "10.0.4.0/24"]

for subnet in subnets:
    if subnet == "10.0.2.0/24":
        continue
    if subnet == "10.0.4.0/24":
        break
    print(subnet)


#while loop
tries = 1

while tries <=4:
    print(f"Connecting to Azure VM... Attempt {tries}")
    if tries ==3:
        print("Connected!")
        break
    tries = tries + 1
## first we setup the tries =1 baseline 
# now we run loop while until condition is meet
# until tries <=4 print it
# to stop the loop after condition is meet  - tries = tries + 1 so each loop 0+1 =1 1+1 =2, 2+1 =3 


##for loop
rg_list = ["prod-rg", "dev-rg", "test-rg", "stage-rg"]
for i in rg_list:
    if i == "test-rg":
        continue
    print(f"Deploying Terraform to: {i}")