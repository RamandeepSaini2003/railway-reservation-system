# Indian Railways Reservation System

A menu-driven, command-line railway reservation system written in Python. You can search trains, book and cancel tickets, check seat availability, calculate fares and view booking history. Bookings are saved to a CSV file, so they are still there the next time you run the program.

## Features

| # | Option | Description |
|---|--------|-------------|
| 1 | Train Search | Find the train serving a source and destination, with its stops |
| 2 | Ticket Booking | Book a ticket by name, route and time slot |
| 3 | Seat Availability | Show the remaining seats on a train (200 seats per train) |
| 4 | Cancellation | Cancel a booking using its ticket number |
| 5 | Fare Calculation | Show the fare for a route |
| 6 | Booking History | List all current bookings |
| 7 | Exit | Close the program |

**Time slots:** 9:10 AM, 12:30 PM, 3:45 PM, 6:40 PM, 9:50 PM

## Requirements

- Python **3.12 or newer** (developed on 3.14). Older versions raise a `SyntaxError` because the code uses nested same-quote f-strings.
- No third-party packages. Only the standard library (`csv`, `pathlib`) is used.

## Project Structure

```
.
├── Railway_Reservation.py   # Entry point: main menu, CSV load/save
├── Train_Search.py          # Train data and route search
├── Ticket_Booking.py        # Booking logic and in-memory reservation store
├── Seat_Availability.py     # Seat count per train
├── Cancellation.py          # Cancel bookings
├── Fare_Calculation.py      # Fare lookup by route
├── Booking_History.py       # Print all bookings
└── booking/
    └── bookings.csv         # Saved bookings (persistent storage)
```

> **Important:** `Railway_Reservation.py` reads and writes `booking/bookings.csv`. Keep `bookings.csv` inside a folder named `booking` next to the scripts. If the folder is missing, the program cannot save bookings and prints a warning.

The `__pycache__/` folder and `.pyc` files are generated automatically and can be ignored or deleted.

## How to Run

```bash
# 1. Set up the folder layout
mkdir booking
mv bookings.csv booking/      # skip this to start with no bookings

# 2. (Optional) create a virtual environment
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate

# 3. Start the program
python Railway_Reservation.py
```

## Usage

```
--- WELCOME TO THE INDIAN RAILWAYS ---

1. Train Search
2. Ticket Booking
3. Seat Availability
4. Cancellation
5. Fare Calculation
6. Booking History
7. Exit

Enter your choice:
```

Enter a number from 1 to 7. City names are not case-sensitive.

### Example: booking a ticket

```
Enter your choice: 2
Enter Your Name: Ramandeep
Enter Your Source Location: Delhi
Enter Your Destination: Chandigarh
Select Time Slot:  1. 9:10AM   2. 12:30PM   3. 3:45PM   4. 6:40PM   5. 9:50PM
Enter your choice: 2

Ticket Booked Successfully.
```

Ticket numbers start at 1001 and go up by 1 for each booking.

## Available Trains

| Train No | Name | Route | Stops |
|----------|------|-------|-------|
| 12001 | Northern Express | Delhi → Chandigarh | Panipat, Karnal, Kurukshetra, Ambala |
| 12002 | Himalayan Express | Chandigarh → Dehradun | Ambala, Yamunanagar, Saharanpur, Haridwar |
| 12003 | Coastal Queen | Mumbai → Goa | Panvel, Ratnagiri, Kankavali, Madgaon |
| 12004 | Desert Star | Jaipur → Jaisalmer | Ajmer, Beawar, Jodhpur, Pokaran |
| 12005 | Southern Breeze | Chennai → Bengaluru | Arakkonam, Katpadi, Bangarapet |
| 12006 | Eastern Pearl | Kolkata → Bhubaneswar | Kharagpur, Balasore, Cuttack |
| 12007 | Western Arrow | Ahmedabad → Mumbai | Vadodara, Surat, Vapi |
| 12008 | Central Link | Nagpur → Hyderabad | Sevagram, Balharshah, Kazipet |
| 12009 | Green Valley Express | Lucknow → Varanasi | Sultanpur, Jaunpur |
| 12010 | Capital Express | Delhi → Bhopal | Agra, Gwalior, Jhansi |

## Data Storage

Bookings are saved to `booking/bookings.csv` after every successful booking or cancellation, and loaded when the program starts.

```csv
ticket_no,name,Train_no,source,destination,time,fare
1001,Ramandeep saini,12003,goa,mumbai,6:40PM,1200
1002,Harman saini,12001,chandigarh,ambala,12:30PM,1000
```
