import Ticket_Booking

def history():
    for i in range(len(Ticket_Booking.reservation["ticket_no"])):
        print("\n------------")
        print(f"\nTICKET NUMBER: {Ticket_Booking.reservation["ticket_no"][i]}")
        print(f"NAME: {Ticket_Booking.reservation["name"][i].upper()}")
        print(f"TRAIN NO: {Ticket_Booking.reservation["Train_no"][i]}")
        print(f"FROM: {Ticket_Booking.reservation["source"][i].upper()}")
        print(f"TO: {Ticket_Booking.reservation["destination"][i].upper()}")
        print(f"TIME: {Ticket_Booking.reservation["time"][i].upper()}")
        print(f"FARE: {Ticket_Booking.reservation["fare"][i]}")