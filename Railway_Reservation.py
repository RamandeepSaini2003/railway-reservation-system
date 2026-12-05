import csv
from pathlib import Path

import Train_Search
import Ticket_Booking
import Seat_Availability
import Cancellation
import Fare_Calculation
import Booking_History

DATA_FILE = Path(__file__).parent / "booking" / "bookings.csv"


def load_bookings():
    if not DATA_FILE.exists():
        save_bookings()
        return

    try:
        with DATA_FILE.open("r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                Ticket_Booking.reservation["ticket_no"].append(int(row["ticket_no"]))
                Ticket_Booking.reservation["name"].append(row["name"])
                Ticket_Booking.reservation["Train_no"].append(int(row["Train_no"]))
                Ticket_Booking.reservation["source"].append(row["source"])
                Ticket_Booking.reservation["destination"].append(row["destination"])
                Ticket_Booking.reservation["time"].append(row["time"])
                Ticket_Booking.reservation["fare"].append(float(row["fare"]) if "." in row["fare"] else int(row["fare"]))

    except (OSError, ValueError, KeyError) as error:
        print(f"Warning: Could not load saved reservations: {error}")


def save_bookings():
    fieldnames = [
        "ticket_no",
        "name",
        "Train_no",
        "source",
        "destination",
        "time",
        "fare"
    ]

    try:
        with DATA_FILE.open("w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()

            total = len(Ticket_Booking.reservation["ticket_no"])

            for i in range(total):
                writer.writerow({
                    "ticket_no": Ticket_Booking.reservation["ticket_no"][i],
                    "name": Ticket_Booking.reservation["name"][i],
                    "Train_no": Ticket_Booking.reservation["Train_no"][i],
                    "source": Ticket_Booking.reservation["source"][i],
                    "destination": Ticket_Booking.reservation["destination"][i],
                    "time": Ticket_Booking.reservation["time"][i],
                    "fare": Ticket_Booking.reservation["fare"][i]
                })

    except OSError as error:
        print(f"Warning: Could not save reservations: {error}")


load_bookings()


while True:
    print("\n\n--- WELCOME TO THE INDIAN RAILWAYS ---")
    print("\n1. Train Search")
    print("2. Ticket Booking")
    print("3. Seat Availability")
    print("4. Cancellation")
    print("5. Fare Calculation")
    print("6. Booking History")
    print("7. Exit")

    try:
        choice = int(input("\nEnter your choice: "))
    except ValueError:
        print("Enter Numerical Value Only!!")
        continue

    if choice == 1:
        source = input("Enter your Source: ").strip().lower()
        destin = input("Enter your Destination: ").strip().lower()
        Train_Search.search(source, destin)

    elif choice == 2:
        n = input("Enter Your Name: ").strip()
        if n == "":
            print("You Have Not Entered Any Name!!")
            continue
        source = input("Enter Your Source Location: ").strip().lower()
        destin = input("Enter Your Destination: ").strip().lower()
        print("Select Time Slot:  1. 9:10AM   2. 12:30PM   3. 3:45PM   4. 6:40PM   5. 9:50PM")

        try:
            time_choice = int(input("Enter your choice: "))
        except ValueError:
            print("Enter Numerical Value Only!!")
            continue

        old_count = len(Ticket_Booking.reservation["ticket_no"])
        Ticket_Booking.book(n, source, destin, time_choice)

        if len(Ticket_Booking.reservation["ticket_no"]) > old_count:
            save_bookings()

    elif choice == 3:
        try:
            seat = int(input("Enter Train Number To Check Seats: "))
            Seat_Availability.seat(seat)
        except ValueError:
            print("Enter Numerical Value Only!!")

    elif choice == 4:
        try:
            ticket_no = int(input("Enter Your Ticket Number: "))
        except ValueError:
            print("Enter Numerical Value Only!!")
            continue

        old_count = len(Ticket_Booking.reservation["ticket_no"])
        Cancellation.cancel(ticket_no)

        if len(Ticket_Booking.reservation["ticket_no"]) < old_count:
            save_bookings()

    elif choice == 5:
        source = input("Enter Your Source Location: ").strip().lower()
        destin = input("Enter Destination: ").strip().lower()
        fare = Fare_Calculation.fare(source, destin)
        print("\n--- Fare Data ---")
        print(f"\nFrom: {source.upper()}")
        print(f"To: {destin.upper()}")
        print(f"Fare: {fare}")

    elif choice == 6:
        Booking_History.history()

    elif choice == 7:
        print("Exiting...")
        break
    else:
        print("You Have Entered Invalid Choice!!")
