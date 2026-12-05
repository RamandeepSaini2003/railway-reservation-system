import Ticket_Booking

def cancel(ticket_no):
    if ticket_no in Ticket_Booking.reservation["ticket_no"]:
        index = Ticket_Booking.reservation["ticket_no"].index(ticket_no)
        Ticket_Booking.reservation["ticket_no"].pop(index)
        Ticket_Booking.reservation["name"].pop(index)
        Ticket_Booking.reservation["Train_no"].pop(index)
        Ticket_Booking.reservation["source"].pop(index)
        Ticket_Booking.reservation["destination"].pop(index)
        Ticket_Booking.reservation["time"].pop(index)
        Ticket_Booking.reservation["fare"].pop(index)
        print("\nBooking Cancelled Successfully.")

    else:
        print(f"\nThere is no Booking with Ticket Number {ticket_no}")