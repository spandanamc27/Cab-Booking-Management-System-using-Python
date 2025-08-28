import random
users = {}
current_user = None
PER_KM_RATE = 10
def generate_distance():
    return random.randint(1, 30)
def calculate_fare(distance):
    return distance * PER_KM_RATE
def register():
    print("--- User Registration ---")
    name = input("Enter your name: ")
    phone = input("Enter phone number: ")
    if phone in users:
        print("User already exists! Try logging in.")
        return
    password = input("Set a password: ")
    users[phone] = {"name": name, "password": password, "bookings": []}
    print("Registration successful! Please login.")

def login():
    global current_user
    print("\n--- User Login ---")
    phone = input("Enter phone number: ")
    password = input("Enter password: ")

    if phone in users and users[phone]["password"] == password:
        current_user = phone
        print(f"Welcome back, {users[phone]['name']}!")
    else:
        print("Invalid login details.")

def book_cab():
    if not current_user:
        print("You must login first to book a cab!")
        return

    print("\n--- Book a Cab ---")
    pickup = input("Enter pickup location: ")
    drop = input("Enter drop location: ")
    distance = generate_distance()
    fare = calculate_fare(distance)

    booking = {
        "pickup": pickup,
        "drop": drop,
        "distance": distance,
        "fare": fare
    }

    users[current_user]["bookings"].append(booking)
    print(f"Booking confirmed! Distance: {distance} km | Fare: ₹{fare}")

def view_history():
    if not current_user:
        print("You must login first to view bookings!")
        return

    print("\n--- Booking History ---")
    bookings = users[current_user]["bookings"]
    if not bookings:
        print("No bookings found.")
        return

    for i, b in enumerate(bookings, 1):
        print(f"{i}. {b['pickup']} -> {b['drop']} | {b['distance']} km | ₹{b['fare']}")


def main():
    while True:
        print("\n===== Cab Booking System =====")
        print("1. Register")
        print("2. Login")
        print("3. Book a Cab")
        print("4. View Booking History")
        print("5. Exit")

        choice = input("Enter choice: ")
        if choice == '1':
            register()
        elif choice == '2':
            login()
        elif choice == '3':
            book_cab()
        elif choice == '4':
            view_history()
        elif choice == '5':
            print("Exiting application. Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
