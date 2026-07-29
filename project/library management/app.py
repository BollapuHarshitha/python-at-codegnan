# User table
users = {
    1234: {'name': "paru", "Email": 'lakshmiparvathi556@gmail.com', 'password': 'pass123'},
    1235: {'name': "paru", "Email": 'lakshmiparvathi556@gmail.com', 'password': 'pass123'}
}

# Bus table
buses = {
    101: {'name': "Orange Travels", 'source': "Guntur", 'destination': "Hyderabad", 'date': "2026-07-20", 'fare': 650, 'total_seats': 40, 'available_seats': 40},
    102: {'name': "VRL Travels", 'source': "Guntur", 'destination': "Vijayawada", 'date': "2026-07-20", 'fare': 150, 'total_seats': 30, 'available_seats': 30}
}

# Booking table
bookings = {}
next_booking_id = 1

# Services
def register(name: str, email: str, password: str) -> int:
    account = max(users.keys()) + 1 if users else 1001
    users[account] = {'name': name, "Email": email, 'password': password}
    return account

# Login
def login(account: int, password: str) -> bool:
    if account in users:
        if password == users[account]['password']:
            return True
        return False
    return False

# search bus function definition
def search_bus(source: str, destination: str, date: str) -> list:
    results = []
    for bus_id in buses:
        bus = buses[bus_id]
        if bus['source'] == source and bus['destination'] == destination and bus['date'] == date:
            results.append((bus_id, bus))
    return results

# book ticket function definition
def book_ticket(account: int, bus_id: int, seats: int) -> str:
    global next_booking_id
    if bus_id not in buses:
        return "Bus not Found"
    if buses[bus_id]['available_seats'] >= seats:
        buses[bus_id]['available_seats'] -= seats
        amount = seats * buses[bus_id]['fare']
        booking_id = next_booking_id
        bookings[booking_id] = {'account': account, 'bus_id': bus_id, 'seats': seats, 'amount': amount, 'status': "Booked"}
        next_booking_id += 1
        return f"Booking successfull with Booking ID {booking_id} and Amount Paid is {amount}"
    return "Insufficient Seats Available"

# cancel ticket function definition
def cancel_ticket(booking_id: int) -> str:
    if booking_id in bookings:
        if bookings[booking_id]['status'] == "Booked":
            bus_id = bookings[booking_id]['bus_id']
            buses[bus_id]['available_seats'] += bookings[booking_id]['seats']
            bookings[booking_id]['status'] = "Cancelled"
            return f"Booking {booking_id} Cancelled successfull"
        return "Booking already Cancelled"
    return "Booking not Found"

# view bookings function definition
def view_bookings(account: int) -> str:
    result = ""
    for booking_id in bookings:
        if bookings[booking_id]['account'] == account:
            result += f"\nBooking ID:{booking_id} Bus:{bookings[booking_id]['bus_id']} Seats:{bookings[booking_id]['seats']} Status:{bookings[booking_id]['status']}"
    if result == "":
        return "No Bookings Found"
    return result

# logout function definition
def logout() -> str:
    return "Thank you using the Bus Ticket Reservation service, Bye Bye..."

# Main function
if __name__ == "__main__":
    print("Welcome to the Bus Ticket Reservation")
    print("1. register \n 2. Login")
    choice = int(input("Select Your choice:"))

    ## calling register function
    if choice == 1:
        name = input("Enter your name:")
        email = input("Enter your email:")
        password = input("Enter your password:")
        account = register(name=name, email=email, password=password)
        print(f"Registration successfull, Your Account Number is {account}")
        # calling login function
    elif choice == 2:
        account = int(input("Enter your account number:"))
        password = input("enter Your password:")
        login_val = login(account=account, password=password)
        while login_val:
            print("The Bus Ticket Reservation providing services")
            print("1. Search Bus \n 2. Book Ticket \n 3. Cancel Ticket \n 4. View Bookings \n 5. Logout")
            choice = int(input("Enter your choice(1-5)"))
            if choice == 1:
                ##call search_bus function
                source = input("Enter source:")
                destination = input("Enter destination:")
                date = input("Enter date(YYYY-MM-DD):")
                results = search_bus(source=source, destination=destination, date=date)
                print(results)
            elif choice == 2:
                bus_id = int(input("Enter Bus ID:"))
                seats = int(input("Enter number of seats:"))
                # call book_ticket function
                res = book_ticket(account=account, bus_id=bus_id, seats=seats)
                print(res)
            elif choice == 3:
                booking_id = int(input("Enter Booking ID to cancel:"))
                # calling cancel_ticket function
                res = cancel_ticket(booking_id=booking_id)
                print(res)
            elif choice == 4:
                # calling view_bookings function
                res = view_bookings(account=account)
                print(res)
            elif choice == 5:
                print(logout())
                exit()
            else:
                print("Invalid Choice, select in between 1-5")
        print("Invalid login credentials")
    else:
        print("Invalid Choice, select in between 1-2")