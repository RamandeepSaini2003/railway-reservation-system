import Train_Search
import Fare_Calculation

reservation = {
    "ticket_no" : [],
    "name" : [],
    "Train_no": [],
    "source" : [],
    "destination" : [],
    "time": [],
    "fare": []
}


def book(n,source,destin,choice):
    fare = Fare_Calculation.fare(source,destin)
    
    if choice in (1,2,3,4,5):

        if source == destin:
            print("You Have Entered Same Source and Destinstion")
        elif source == "delhi":
            if destin in ("panipat","karnal","chandigarh","ambala","kurukshetra"):
    
                if choice == 1:
                    reservation["time"].append("9:10AM")
                elif choice == 2:
                    reservation["time"].append("12:30PM")
                elif choice == 3:
                    reservation["time"].append("3:45PM")
                elif choice == 4:
                    reservation["time"].append("6:40PM")
                elif choice == 5:
                    reservation["time"].append("9:50PM")
            
                if len(reservation["ticket_no"]) == 0:
                    reservation["ticket_no"].append(1001)
                else:
                    reservation["ticket_no"].append(reservation["ticket_no"][-1]+1)
                reservation["name"].append(n)
                reservation["Train_no"].append(Train_Search.train[0]["Train_no"])
                reservation["source"].append(source)
                reservation["destination"].append(destin)
                reservation["fare"].append(fare)
                print("\nTicket Booked Successfully.")


            elif destin in ("agra","gwalior","jhansi","bhopal"):

                if choice == 1:
                    reservation["time"].append("9:10AM")
                elif choice == 2:
                    reservation["time"].append("12:30PM")
                elif choice == 3:
                    reservation["time"].append("3:45PM")
                elif choice == 4:
                    reservation["time"].append("6:40PM")
                elif choice == 5:
                    reservation["time"].append("9:50PM")
            
                if len(reservation["ticket_no"]) == 0:
                    reservation["ticket_no"].append(1001)
                else:
                    reservation["ticket_no"].append(reservation["ticket_no"][-1]+1)
                reservation["name"].append(n)
                reservation["Train_no"].append(Train_Search.train[9]["Train_no"])
                reservation["source"].append(source)
                reservation["destination"].append(destin)
                reservation["fare"].append(fare)
                print("\nTicket Booked Successfully.")
            
            else:
                print("\nTrain Not Available For This Route!!")


        elif source in ("panipat","karnal","kurukshetra","ambala","chandigarh"):
            if destin in ("delhi","karnal","panipat","kurukshetra","ambala","chandigarh"):

                if choice == 1:
                    reservation["time"].append("9:10AM")
                elif choice == 2:
                    reservation["time"].append("12:30PM")
                elif choice == 3:
                    reservation["time"].append("3:45PM")
                elif choice == 4:
                    reservation["time"].append("6:40PM")
                elif choice == 5:
                    reservation["time"].append("9:50PM")

                if len(reservation["ticket_no"]) == 0:
                    reservation["ticket_no"].append(1001)
                else:
                    reservation["ticket_no"].append(reservation["ticket_no"][-1]+1)
                reservation["name"].append(n)
                reservation["Train_no"].append(Train_Search.train[0]["Train_no"])
                reservation["source"].append(source)
                reservation["destination"].append(destin)
                reservation["fare"].append(fare)
                print("\nTicket Booked Successfully.")

            elif source in ("chandigarh","ambala") and destin in ("dehradun","yamunanagar","saharanpur","haridwar"):

                if choice == 1:
                    reservation["time"].append("9:10AM")
                elif choice == 2:
                    reservation["time"].append("12:30PM")
                elif choice == 3:
                    reservation["time"].append("3:45PM")
                elif choice == 4:
                    reservation["time"].append("6:40PM")
                elif choice == 5:
                    reservation["time"].append("9:50PM")

                if len(reservation["ticket_no"]) == 0:
                    reservation["ticket_no"].append(1001)
                else:
                    reservation["ticket_no"].append(reservation["ticket_no"][-1]+1)
                reservation["name"].append(n)
                reservation["Train_no"].append(Train_Search.train[1]["Train_no"])
                reservation["source"].append(source)
                reservation["destination"].append(destin)
                reservation["fare"].append(fare)
                print("\nTicket Booked Successfully.")

            else:
                print("\nTrain Not Available For This Route!!")


        elif source in ("agra","gwalior","jhansi","bhopal"):
            if destin in ("delhi","agra","gwalior","jhansi","bhopal"):
            
                if choice == 1:
                    reservation["time"].append("9:10AM")
                elif choice == 2:
                    reservation["time"].append("12:30PM")
                elif choice == 3:
                    reservation["time"].append("3:45PM")
                elif choice == 4:
                    reservation["time"].append("6:40PM")
                elif choice == 5:
                    reservation["time"].append("9:50PM")
    
                if len(reservation["ticket_no"]) == 0:
                    reservation["ticket_no"].append(1001)
                else:
                    reservation["ticket_no"].append(reservation["ticket_no"][-1]+1)
                reservation["name"].append(n)
                reservation["Train_no"].append(Train_Search.train[9]["Train_no"])
                reservation["source"].append(source)
                reservation["destination"].append(destin)
                reservation["fare"].append(fare)
                print("\nTicket Booked Successfully.")

            else:
                print("\nTrain Not Available For This Route!!")


        elif source in ("chandigarh","dehradun","ambala","yamunanagar","saharanpur","haridwar"):
            if destin in ("chandigarh","dehradun","ambala","yamunanagar","saharanpur","haridwar"):
            
                if choice == 1:
                    reservation["time"].append("9:10AM")
                elif choice == 2:
                    reservation["time"].append("12:30PM")
                elif choice == 3:
                    reservation["time"].append("3:45PM")
                elif choice == 4:
                    reservation["time"].append("6:40PM")
                elif choice == 5:
                    reservation["time"].append("9:50PM")
                
                if len(reservation["ticket_no"]) == 0:
                    reservation["ticket_no"].append(1001)
                else:
                    reservation["ticket_no"].append(reservation["ticket_no"][-1]+1)
                reservation["name"].append(n)
                reservation["Train_no"].append(Train_Search.train[1]["Train_no"])
                reservation["source"].append(source)
                reservation["destination"].append(destin)
                reservation["fare"].append(fare)
                print("\nTicket Booked Successfully.")

            else:
                print("\nTrain Not Available For This Route!!")


        elif source in ("goa","panvel","ratnagiri","kankavali","madgaon"):
            if destin in ("mumbai","goa","panvel","ratnagiri","kankavali","madgaon"):
                
                if choice == 1:
                    reservation["time"].append("9:10AM")
                elif choice == 2:
                    reservation["time"].append("12:30PM")
                elif choice == 3:
                    reservation["time"].append("3:45PM")
                elif choice == 4:
                    reservation["time"].append("6:40PM")
                elif choice == 5:
                    reservation["time"].append("9:50PM")
            
                if len(reservation["ticket_no"]) == 0:
                    reservation["ticket_no"].append(1001)
                else:
                    reservation["ticket_no"].append(reservation["ticket_no"][-1]+1)
                reservation["name"].append(n)
                reservation["Train_no"].append(Train_Search.train[2]["Train_no"])
                reservation["source"].append(source)
                reservation["destination"].append(destin)
                reservation["fare"].append(fare)
                print("\nTicket Booked Successfully.")

            else:
                print("\nTrain Not Available For This Route!!")


        elif source == "mumbai":
            if destin in ("goa","panvel","ratnagiri","kankavali","madgaon"):
            
                if choice == 1:
                    reservation["time"].append("9:10AM")
                elif choice == 2:
                    reservation["time"].append("12:30PM")
                elif choice == 3:
                    reservation["time"].append("3:45PM")
                elif choice == 4:
                    reservation["time"].append("6:40PM")
                elif choice == 5:
                    reservation["time"].append("9:50PM")
            
                if len(reservation["ticket_no"]) == 0:
                    reservation["ticket_no"].append(1001)
                else:
                    reservation["ticket_no"].append(reservation["ticket_no"][-1]+1)
                reservation["name"].append(n)
                reservation["Train_no"].append(Train_Search.train[2]["Train_no"])
                reservation["source"].append(source)
                reservation["destination"].append(destin)
                reservation["fare"].append(fare)
                print("\nTicket Booked Successfully.")


            elif destin in ("ahmedabad","vadodara","surat","vapi"):
            
                if choice == 1:
                    reservation["time"].append("9:10AM")
                elif choice == 2:
                    reservation["time"].append("12:30PM")
                elif choice == 3:
                    reservation["time"].append("3:45PM")
                elif choice == 4:
                    reservation["time"].append("6:40PM")
                elif choice == 5:
                    reservation["time"].append("9:50PM")
            
                if len(reservation["ticket_no"]) == 0:
                    reservation["ticket_no"].append(1001)
                else:
                    reservation["ticket_no"].append(reservation["ticket_no"][-1]+1)
                reservation["name"].append(n)
                reservation["Train_no"].append(Train_Search.train[6]["Train_no"])
                reservation["source"].append(source)
                reservation["destination"].append(destin)
                reservation["fare"].append(fare)
                print("\nTicket Booked Successfully.")

            else:
                print("\nTrain Not Available For This Route!!")


        elif source in ("jaipur","jaisalmer","ajmer","pokaran","beawar","jodhpur"):
            if destin in ("jaipur","jaisalmer","ajmer","pokaran","beawar","jodhpur"):
            
                if choice == 1:
                    reservation["time"].append("9:10AM")
                elif choice == 2:
                    reservation["time"].append("12:30PM")
                elif choice == 3:
                    reservation["time"].append("3:45PM")
                elif choice == 4:
                    reservation["time"].append("6:40PM")
                elif choice == 5:
                    reservation["time"].append("9:50PM")
               
                if len(reservation["ticket_no"]) == 0:
                    reservation["ticket_no"].append(1001)
                else:
                    reservation["ticket_no"].append(reservation["ticket_no"][-1]+1)
                reservation["name"].append(n)
                reservation["Train_no"].append(Train_Search.train[3]["Train_no"])
                reservation["source"].append(source)
                reservation["destination"].append(destin)
                reservation["fare"].append(fare)
                print("\nTicket Booked Successfully.")

            else:
                print("\nTrain Not Available For This Route!!")


        elif source in ("chennai","bengaluru","arakkonam","katpadi","bangarapet"):
            if destin in ("chennai","bengaluru","arakkonam","katpadi","bangarapet"):
            
                if choice == 1:
                    reservation["time"].append("9:10AM")
                elif choice == 2:
                    reservation["time"].append("12:30PM")
                elif choice == 3:
                    reservation["time"].append("3:45PM")
                elif choice == 4:
                    reservation["time"].append("6:40PM")
                elif choice == 5:
                    reservation["time"].append("9:50PM")
               
                if len(reservation["ticket_no"]) == 0:
                    reservation["ticket_no"].append(1001)
                else:
                    reservation["ticket_no"].append(reservation["ticket_no"][-1]+1)
                reservation["name"].append(n)
                reservation["Train_no"].append(Train_Search.train[4]["Train_no"])
                reservation["source"].append(source)
                reservation["destination"].append(destin)
                reservation["fare"].append(fare)
                print("\nTicket Booked Successfully.")

            else:
                print("\nTrain Not Available For This Route!!")


        elif source in ("kolkata","bhubaneswar","kharagpur","balasore","cuttack"):
            if destin in ("kolkata","bhubaneswar","kharagpur","balasore","cuttack"):
            
                if choice == 1:
                    reservation["time"].append("9:10AM")
                elif choice == 2:
                    reservation["time"].append("12:30PM")
                elif choice == 3:
                    reservation["time"].append("3:45PM")
                elif choice == 4:
                    reservation["time"].append("6:40PM")
                elif choice == 5:
                    reservation["time"].append("9:50PM")
                
                if len(reservation["ticket_no"]) == 0:
                    reservation["ticket_no"].append(1001)
                else:
                    reservation["ticket_no"].append(reservation["ticket_no"][-1]+1)
                reservation["name"].append(n)
                reservation["Train_no"].append(Train_Search.train[5]["Train_no"])
                reservation["source"].append(source)
                reservation["destination"].append(destin)
                reservation["fare"].append(fare)
                print("\nTicket Booked Successfully.")

            else:
                print("\nTrain Not Available For This Route!!")


        elif source in ("ahmedabad","vadodara","surat","vapi"):
            if destin in ("mumbai","ahmedabad","vadodara","surat","vapi"):
            
                if choice == 1:
                    reservation["time"].append("9:10AM")
                elif choice == 2:
                    reservation["time"].append("12:30PM")
                elif choice == 3:
                    reservation["time"].append("3:45PM")
                elif choice == 4:
                    reservation["time"].append("6:40PM")
                elif choice == 5:
                    reservation["time"].append("9:50PM")
            
                if len(reservation["ticket_no"]) == 0:
                    reservation["ticket_no"].append(1001)
                else:
                    reservation["ticket_no"].append(reservation["ticket_no"][-1]+1)
                reservation["name"].append(n)
                reservation["Train_no"].append(Train_Search.train[6]["Train_no"])
                reservation["source"].append(source)
                reservation["destination"].append(destin)
                reservation["fare"].append(fare)
                print("\nTicket Booked Successfully.")

            else:
                print("\nTrain Not Available For This Route!!")


        elif source in ("nagpur","hyderabad","sevagram","balharshah","kazipet"):
            if destin in ("nagpur","hyderabad","sevagram","balharshah","kazipet"):
            
                if choice == 1:
                    reservation["time"].append("9:10AM")
                elif choice == 2:
                    reservation["time"].append("12:30PM")
                elif choice == 3:
                    reservation["time"].append("3:45PM")
                elif choice == 4:
                    reservation["time"].append("6:40PM")
                elif choice == 5:
                    reservation["time"].append("9:50PM")
           
                if len(reservation["ticket_no"]) == 0:
                    reservation["ticket_no"].append(1001)
                else:
                    reservation["ticket_no"].append(reservation["ticket_no"][-1]+1)
                reservation["name"].append(n)
                reservation["Train_no"].append(Train_Search.train[7]["Train_no"])
                reservation["source"].append(source)
                reservation["destination"].append(destin)
                reservation["fare"].append(fare)
                print("\nTicket Booked Successfully.")

            else:
                print("\nTrain Not Available For This Route!!")


        elif source in ("lucknow","varanasi","sultanpur","jaunpur"):
            if destin in ("lucknow","varanasi","sultanpur","jaunpur"):
            
                if choice == 1:
                    reservation["time"].append("9:10AM")
                elif choice == 2:
                    reservation["time"].append("12:30PM")
                elif choice == 3:
                    reservation["time"].append("3:45PM")
                elif choice == 4:
                    reservation["time"].append("6:40PM")
                elif choice == 5:
                    reservation["time"].append("9:50PM")
           
                if len(reservation["ticket_no"]) == 0:
                    reservation["ticket_no"].append(1001)
                else:
                    reservation["ticket_no"].append(reservation["ticket_no"][-1]+1)
                reservation["name"].append(n)
                reservation["Train_no"].append(Train_Search.train[8]["Train_no"])
                reservation["source"].append(source)
                reservation["destination"].append(destin)
                reservation["fare"].append(fare)
                print("\nTicket Booked Successfully.")

            else:
                print("\nTrain Not Available For This Route!!")


        else:
            print("Train Not Available For This Route!!")

    else:
        print("You Have Entered Incorrect Choice for Time!!")
