from storage import save_services
from customer import Customer
from provider import ServiceProvider
from admin import Admin
from service import Service
from provider_service import ProviderService
from booking import Booking


from storage import save_customers
from storage import save_providers
from storage import save_services
from storage import save_provider_services
from storage import save_bookings


customers = []
providers = []
services = []
provider_services = []
bookings = []

admin = Admin("Admin", "admin@fundilink.com", "0798765432")


# MAIN MENU

def main_menu():
    while True:
        print("\n========== FUNDILINK ==========")
        print("1. Register Customer")
        print("2. Register Provider")
        print("3. Add Service Category")
        print("4. Add Service Offering")
        print("5. View Available Services")
        print("6. Book a Service")
        print("7. View All Bookings")
        print("8. Update Service Price")
        print("9. Update Booking Status")
        print("10. View Customer Bookings")
        print("11. View Provider Services")
        print("12. View Providers by Service")
        print("13. Exit")


        choice = input("Enter your choice: ")

        if choice == "1":
            register_customer()

        elif choice == "2":
            register_provider()

        elif choice == "3":
            add_service_category()

        elif choice == "4":
            add_provider_service()

        elif choice == "5":
            view_available_services()

        elif choice == "6":
            book_service()

        elif choice == "7":
            admin.view_bookings(bookings)

        elif choice == "8":
            update_service_price()

        elif choice == "9":
            update_booking_status()
        elif choice == "10":
            show_customer_bookings()

        elif choice == "11":
            show_provider_services()

        elif choice == "12":
            show_service_providers()

        elif choice == "13":
            break

# CUSTOMER REGISTRATION

def register_customer():
    name = input("Enter name: ").strip()
    email = input("Enter email: ").strip().lower()
    phone = input("Enter phone: ").strip()

    if not name or not email or not phone:
        print("All fields are required")
        return

    for customer in customers:
        if customer.email.lower() == email:
            print("Customer already exists")
            return

    customers.append(Customer(name, email, phone))
    save_customers(customers)
    print("Customer registered successfully")


# PROVIDER REGISTRATION

def register_provider():
    name = input("Enter name: ").strip()
    email = input("Enter email: ").strip().lower()
    phone = input("Enter phone: ").strip()
    location = input("Enter location: ").strip()

    if not name or not email or not phone or not location:
        print("All fields are required")
        return

    for provider in providers:
        if provider.email.lower() == email:
            print("Provider already exists")
            return

    providers.append(ServiceProvider(name, email, phone, location))

    save_providers(providers)

    print("Provider registered successfully")


# ADD SERVICE CATEGORY

def add_service_category():
    name = input("Enter service name: ").strip()
    description = input("Enter description: ").strip()

    if not name or not description:
        print("All fields are required")
        return

    for service in services:
        if service.name.lower() == name.lower():
            print("Service already exists")
            return

    service = Service(name, description)

    services.append(service)

    save_services(services)

    print("Service category added successfully")


# FIND CUSTOMER

def find_customer():
    email = input("Enter registered email: ").strip().lower()

    for customer in customers:
        if customer.email.lower() == email:
            return customer

    print("Customer not found")
    return None


# FIND PROVIDER

def find_provider():
    email = input("Enter registered email: ").strip().lower()

    for provider in providers:
        if provider.email.lower() == email:
            return provider

    print("Provider not found")
    return None


# ADD SERVICE OFFERING

def add_provider_service():
    provider = find_provider()

    if provider is None:
        return

    if not services:
        print("No service categories available")
        return

    for index, service in enumerate(services, start=1):
        print(f"{index}. {service.name}")

    try:
        choice = int(input("Select service: "))
        price = int(input("Enter price: "))
    except ValueError:
        print("Enter a valid number")
        return

    if choice < 1 or choice > len(services):
        print("Invalid selection")
        return

    if price <= 0:
        print("Invalid price")
        return

    service = services[choice - 1]

    offering = ProviderService(provider, service, price)

    if offering.price is not None:
        provider_services.append(offering)

        save_provider_services(provider_services)

        print("Service offering added successfully")
def view_available_services():
    if not provider_services:
        print("No services available")
        return

    for offering in provider_services:
        print(offering)

def book_service():
    customer = find_customer()

    if customer is None:
        return

    if not provider_services:
        print("No services available")
        return

    index = 1

    for offering in provider_services:
        print(f"{index}. {offering}")
        index += 1

    try:
        choice = int(input("Select a service: "))
    except ValueError:
        print("Invalid selection")
        return

    if choice < 1 or choice > len(provider_services):
        print("Invalid selection")
        return

    offering = provider_services[choice - 1]

    date = input("Enter booking date: ").strip()

    if not date:
        print("Booking date is required")
        return

    booking = Booking(customer, offering, date)

    bookings.append(booking)

    save_bookings(bookings)

    print("Booking created successfully")

def update_service_price():
    provider = find_provider()

    if provider is None:
        return

    if not provider.services:
        print("You have no registered services")
        return

    index = 1

    for offering in provider.services:
        print(f"{index}. {offering}")
        index += 1

    try:
        choice = int(input("Select service: "))
        new_price = int(input("Enter new price: "))
    except ValueError:
        print("Enter a valid number")
        return

    if choice < 1 or choice > len(provider.services):
        print("Invalid selection")
        return

    if new_price <= 0:
        print("Invalid price")
        return

    offering = provider.services[choice - 1]

    offering.price = new_price

    save_provider_services(provider_services)

    print("Price updated successfully")

def update_booking_status():
    provider = find_provider()

    if provider is None:
        return

    if not provider.bookings:
        print("No bookings received")
        return

    index = 1

    for booking in provider.bookings:
        print(f"{index}. {booking}")
        index += 1

    try:
        choice = int(input("Select booking: "))
    except ValueError:
        print("Invalid selection")
        return

    if choice < 1 or choice > len(provider.bookings):
        print("Invalid selection")
        return

    booking = provider.bookings[choice - 1]

    print("Available statuses: Pending, Confirmed, Completed, Cancelled")

    new_status = input("Enter new status: ").strip().capitalize()

    if new_status not in ["Pending", "Confirmed", "Completed", "Cancelled"]:
        print("Invalid status")
        return

    booking.status = new_status

    save_bookings(bookings)


    print("Booking status updated successfully")

def show_customer_bookings():
    customer = find_customer()

    if customer is None:
        return

    if not customer.bookings:
        print("No bookings available")
        return

    print(f"Customer: {customer.name}")

    for booking in customer.bookings:
        print(booking)

def show_provider_services():
    provider = find_provider()

    if provider is None:
        return

    provider.display_services()

def show_service_providers():
    for service in services:
        print(f"\nService: {service.name}")

        for offering in service.providers:
            print(offering.provider.name)