import Ticket_Booking

def seat(train_no):
    if train_no in (12001,12002,12003,12004,12005,12006,12007,12008,12009,12010):
       print(f"\n{200-Ticket_Booking.reservation["Train_no"].count(train_no)} Seats Available in Train Number {train_no}")

    else:
        print("Enter a Valid Train Number!!")