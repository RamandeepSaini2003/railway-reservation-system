train = [{
    "Train_no" : 12001,
    "Name" : "Northern Express",
    "Source": "Delhi",
    "Destination" : "Chandigarh",
    "Stop": ["Panipat","Karnal","Kurukshetra","Ambala"]
},
{
    "Train_no" : 12002,
    "Name" : "Himalayan Express",
    "Source": "Chandigarh",
    "Destination" : "Dehradun",
    "Stop": ["Ambala","Yamunanagar","Saharanpur","Haridwar"]
},
{
    "Train_no" : 12003,
    "Name" : "Coastal Queen",
    "Source": "Mumbai",
    "Destination" : "Goa",
    "Stop": ["Panvel","Ratnagiri","Kankavali","Madgaon"]
},
{
    "Train_no" : 12004,
    "Name" : "Desert Star",
    "Source": "Jaipur",
    "Destination" : "Jaisalmer",
    "Stop": ["Ajmer","Beawar","Jodhpur","Pokaran"]
},
{
    "Train_no" : 12005,
    "Name" : "Southern Breeze",
    "Source": "Chennai",
    "Destination" : "Bengaluru",
    "Stop": ["Arakkonam","Katpadi","Bangarapet"]
},
{
    "Train_no" : 12006,
    "Name" : "Eastern Pearl",
    "Source": "Kolkata",
    "Destination" : "Bhubaneswar",
    "Stop": ["Kharagpur","Balasore","Cuttack"]
},
{
    "Train_no" : 12007,
    "Name" : "Western Arrow",
    "Source": "Ahmedabad",
    "Destination" : "Mumbai",
    "Stop": ["Vadodara","Surat","Vapi"]
},
{
    "Train_no" : 12008,
    "Name" : "Central Link",
    "Source": "Nagpur",
    "Destination" : "Hyderabad",
    "Stop": ["Sevagram","Balharshah","Kazipet"]
},
{
    "Train_no" : 12009,
    "Name" : "Green Valley Express",
    "Source": "Lucknow",
    "Destination" : "Varanasi",
    "Stop": ["Sultanpur","Jaunpur"]
},
{
    "Train_no" : 12010,
    "Name" : "Capital Express",
    "Source": "Delhi",
    "Destination" : "Bhopal",
    "Stop": ["Agra","Gwalior","Jhansi"]
}]

def search(source,destin):
    if source == destin:
            print("You Have Entered Same Source and Destination!!")

    elif source == "delhi":
        if destin in ("panipat","karnal","kurukshetra","ambala","chandigarh"):
            print(f"\nTrain No: {train[0]["Train_no"]}")
            print(f"Train Name: {train[0]["Name"]}")
            print(f"Train Source: {train[0]["Source"]}")
            print(f"Train Destination: {train[0]["Destination"]}")
            print("Stops:",end = " ")
            for i in range(len(train[0]["Stop"])):
                print(f"{train[0]["Stop"][i]}",end = "   ")

        elif destin in ("agra","gwalior","jhansi","bhopal"):
            print(f"\nTrain No: {train[9]["Train_no"]}")
            print(f"Train Name: {train[9]["Name"]}")
            print(f"Train Source: {train[9]["Source"]}")
            print(f"Train Destination: {train[9]["Destination"]}")
            print("Stops:",end = " ")
            for i in range(len(train[9]["Stop"])):
                print(f"{train[9]["Stop"][i]}",end = "   ")

        else:
            print("\nTrain Not Available For This Route!!")


    elif source in ("panipat","karnal","kurukshetra","ambala","chandigarh"):
        if destin in ("delhi","panipat","karnal","kurukshetra","ambala","chandigarh"):
            print(f"\nTrain No: {train[0]["Train_no"]}")
            print(f"Train Name: {train[0]["Name"]}")
            print(f"Train Source: {train[0]["Source"]}")
            print(f"Train Destination: {train[0]["Destination"]}")
            print("Stops:",end = " ")
            for i in range(len(train[0]["Stop"])):
                print(f"{train[0]["Stop"][i]}",end = "   ")

        elif source in ("chandigarh","ambala") and destin in ("dehradun","yamunanagar","saharanpur","haridwar"):
            print(f"\nTrain No: {train[1]["Train_no"]}")
            print(f"Train Name: {train[1]["Name"]}")
            print(f"Train Source: {train[1]["Source"]}")
            print(f"Train Destination: {train[1]["Destination"]}")
            print("Stops:",end = " ")
            for i in range(len(train[1]["Stop"])):
                print(f"{train[1]["Stop"][i]}",end = "   ")

        else:
            print("\nTrain Not Available For This Route!!")


    elif source in ("agra","gwalior","jhansi","bhopal"):
        if destin in ("delhi","agra","gwalior","jhansi","bhopal"):
            print(f"\nTrain No: {train[9]["Train_no"]}")
            print(f"Train Name: {train[9]["Name"]}")
            print(f"Train Source: {train[9]["Source"]}")
            print(f"Train Destination: {train[9]["Destination"]}")
            print("Stops:",end = " ")
            for i in range(len(train[9]["Stop"])):
                print(f"{train[9]["Stop"][i]}",end = "   ")

        else:
            print("\nTrain Not Available For This Route!!")


    elif source in ("chandigarh","dehradun","ambala","yamunanagar","saharanpur","haridwar"):
        if destin in ("chandigarh","dehradun","ambala","yamunanagar","saharanpur","haridwar"):
            print(f"\nTrain No: {train[1]["Train_no"]}")
            print(f"Train Name: {train[1]["Name"]}")
            print(f"Train Source: {train[1]["Source"]}")
            print(f"Train Destination: {train[1]["Destination"]}")
            print("Stops:",end = " ")
            for i in range(len(train[1]["Stop"])):
                print(f"{train[1]["Stop"][i]}",end = "   ")

        else:
            print("\nTrain Not Available For This Route!!")


    elif source in ("goa","panvel","ratnagiri","kankavali","madgaon"):
        if destin in ("mumbai","goa","panvel","ratnagiri","kankavali","madgaon"):
            print(f"\nTrain No: {train[2]["Train_no"]}")
            print(f"Train Name: {train[2]["Name"]}")
            print(f"Train Source: {train[2]["Source"]}")
            print(f"Train Destination: {train[2]["Destination"]}")
            print("Stops:",end = " ")
            for i in range(len(train[2]["Stop"])):
                print(f"{train[2]["Stop"][i]}",end = "   ")

        else:
            print("\nTrain Not Available For This Route!!")


    elif source == "mumbai":
        if destin in ("goa","panvel","ratnagiri","kankavali","madgaon"):
            print(f"\nTrain No: {train[2]["Train_no"]}")
            print(f"Train Name: {train[2]["Name"]}")
            print(f"Train Source: {train[2]["Source"]}")
            print(f"Train Destination: {train[2]["Destination"]}")
            print("Stops:",end = " ")
            for i in range(len(train[2]["Stop"])):
                print(f"{train[2]["Stop"][i]}",end = "   ")

        elif destin in ("ahmedabad","vadodara","surat","vapi"):
            print(f"\nTrain No: {train[6]["Train_no"]}")
            print(f"Train Name: {train[6]["Name"]}")
            print(f"Train Source: {train[6]["Source"]}")
            print(f"Train Destination: {train[6]["Destination"]}")
            print("Stops:",end = " ")
            for i in range(len(train[6]["Stop"])):
                print(f"{train[6]["Stop"][i]}",end = "   ")

        else:
            print("\nTrain Not Available For This Route!!")


    elif source in ("jaipur","jaisalmer","ajmer","beawar","jodhpur","pokaran"):
        if destin in ("jaipur","jaisalmer","ajmer","beawar","jodhpur","pokaran"):
            print(f"\nTrain No: {train[3]["Train_no"]}")
            print(f"Train Name: {train[3]["Name"]}")
            print(f"Train Source: {train[3]["Source"]}")
            print(f"Train Destination: {train[3]["Destination"]}")
            print("Stops:",end = " ")
            for i in range(len(train[3]["Stop"])):
                print(f"{train[3]["Stop"][i]}",end = "   ")

        else:
            print("\nTrain Not Available For This Route!!")


    elif source in ("chennai","bengaluru","arakkonam","katpadi","bangarapet"):
        if destin in ("chennai","bengaluru","arakkonam","katpadi","bangarapet"):
            print(f"\nTrain No: {train[4]["Train_no"]}")
            print(f"Train Name: {train[4]["Name"]}")
            print(f"Train Source: {train[4]["Source"]}")
            print(f"Train Destination: {train[4]["Destination"]}")
            print("Stops:",end = " ")
            for i in range(len(train[4]["Stop"])):
                print(f"{train[4]["Stop"][i]}",end = "   ")

        else:
            print("\nTrain Not Available For This Route!!")


    elif source in ("kolkata","bhubaneswar","kharagpur","balasore","cuttack"):
        if destin in ("kolkata","bhubaneswar","kharagpur","balasore","cuttack"):
            print(f"\nTrain No: {train[5]["Train_no"]}")
            print(f"Train Name: {train[5]["Name"]}")
            print(f"Train Source: {train[5]["Source"]}")
            print(f"Train Destination: {train[5]["Destination"]}")
            print("Stops:",end = " ")
            for i in range(len(train[5]["Stop"])):
                print(f"{train[5]["Stop"][i]}",end = "   ")

        else:
            print("\nTrain Not Available For This Route!!")


    elif source in ("ahmedabad","vadodara","surat","vapi"):
        if destin in ("ahmedabad","mumbai","vadodara","surat","vapi"):
            print(f"\nTrain No: {train[6]["Train_no"]}")
            print(f"Train Name: {train[6]["Name"]}")
            print(f"Train Source: {train[6]["Source"]}")
            print(f"Train Destination: {train[6]["Destination"]}")
            print("Stops:",end = " ")
            for i in range(len(train[6]["Stop"])):
                print(f"{train[6]["Stop"][i]}",end = "   ")

        else:
            print("\nTrain Not Available For This Route!!")


    elif source in ("nagpur","hyderabad","sevagram","balharshah","kazipet"):
        if destin in ("nagpur","hyderabad","sevagram","balharshah","kazipet"):
            print(f"\nTrain No: {train[7]["Train_no"]}")
            print(f"Train Name: {train[7]["Name"]}")
            print(f"Train Source: {train[7]["Source"]}")
            print(f"Train Destination: {train[7]["Destination"]}")
            print("Stops:",end = " ")
            for i in range(len(train[7]["Stop"])):
                print(f"{train[7]["Stop"][i]}",end = "   ")

        else:
            print("\nTrain Not Available For This Route!!")


    elif source in ("lucknow","varanasi","sultanpur","jaunpur"):
        if destin in ("lucknow","varanasi","sultanpur","jaunpur"):
            print(f"\nTrain No: {train[8]["Train_no"]}")
            print(f"Train Name: {train[8]["Name"]}")
            print(f"Train Source: {train[8]["Source"]}")
            print(f"Train Destination: {train[8]["Destination"]}")
            print("Stops:",end = " ")
            for i in range(len(train[8]["Stop"])):
                print(f"{train[8]["Stop"][i]}",end = "   ")

        else:
            print("\nTrain Not Available For This Route!!")


    else:
        print("\nTrain Not Available For This Route!!")