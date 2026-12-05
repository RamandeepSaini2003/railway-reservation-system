def fare(source,destin):
    if source == destin:
        print("You Have Entered Same Source and Destinstion")
    elif source == "delhi":
        if destin in ("panipat","karnal","chandigarh","ambala","kurukshetra"):
            fare = 1000
            return fare
                
        elif destin in ("agra","gwalior","jhansi","bhopal"):
            fare = 1500
            return fare
    
    elif source in ("panipat","karnal","kurukshetra","ambala","chandigarh"):
        if destin in ("delhi","karnal","panipat","kurukshetra","ambala","chandigarh"):
            fare = 1000
            return fare
        elif source in ("chandigarh","ambala") and destin in ("dehradun","yamunanagar","saharanpur","haridwar"):
            return 850
            
    elif source in ("agra","gwalior","jhansi","bhopal"):
        if destin in ("delhi","agra","gwalior","jhansi","bhopal"):
            fare = 1500
            return fare
                
    elif source in ("chandigarh","dehradun","ambala","yamunanagar","saharanpur","haridwar"):
        if destin in ("chandigarh","dehradun","ambala","yamunanagar","saharanpur","haridwar"):
            fare = 850
            return fare
    
    elif source in ("goa","panvel","ratnagiri","kankavali","madgaon"):
        if destin in ("mumbai","goa","panvel","ratnagiri","kankavali","madgaon"):
            fare = 1200
            return fare
    
    elif source == "mumbai":
        if destin in ("goa","panvel","ratnagiri","kankavali","madgaon"):
            fare = 1200
            return fare
    
        elif destin in ("ahmedabad","vadodara","surat","vapi"):
            fare = 800
            return fare
    
    elif source in ("jaipur","jaisalmer","ajmer","pokaran","beawar","jodhpur"):
        if destin in ("jaipur","jaisalmer","ajmer","pokaran","beawar","jodhpur"):
            fare = 950
            return fare
    
    elif source in ("chennai","bengaluru","arakkonam","katpadi","bangarapet"):
        if destin in ("chennai","bengaluru","arakkonam","katpadi","bangarapet"):
            fare = 700
            return fare    
              
    elif source in ("kolkata","bhubaneswar","kharagpur","balasore","cuttack"):
        if destin in ("kolkata","bhubaneswar","kharagpur","balasore","cuttack"):
            fare = 900
            return fare    
                
    elif source in ("ahmedabad","vadodara","surat","vapi"):
        if destin in ("mumbai","ahmedabad","vadodara","surat","vapi"):
            fare = 800
            return fare
               
    elif source in ("nagpur","hyderabad","sevagram","balharshah","kazipet"):
        if destin in ("nagpur","hyderabad","sevagram","balharshah","kazipet"):
            fare = 1100
            return fare
    
    elif source in ("lucknow","varanasi","sultanpur","jaunpur"):
        if destin in ("lucknow","varanasi","sultanpur","jaunpur"):
            fare = 600
            return fare
    
    else:
        print("TRAIN IS NOT AVAILABLE FOR THIS ROUTE!!")
        