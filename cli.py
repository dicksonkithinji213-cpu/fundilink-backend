from customer import Customer
from provider import ServiceProvider
from admin import Admin
from service import Service
from service import Service
from provider_service import ProviderService
from booking import Booking

customers = []
providers = []
services = []
provider_services = []
bookings = []

admin = Admin("Admin", "admin@fundilink.com", "0798765432")


def main_menu():
    while True:
        print("\n========== WELCOME TO FUNDILINK ==========")
        print("1. Customer")
        print("2. Service Provider")
        print("3. Administrator")
        print("4. View Available Services")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            customer_menu()

        elif choice == "2":
            provider_menu()

        elif choice == "3":
            admin_menu()

        elif choice == "4":
            view_available_services()

        elif choice == "5":
            print("Thank you for using FundiLink")
            break

        else:
            print("Invalid choice")


def customer_menu():
    while True:
        print("\n========== CUSTOMER MENU ==========")
        print("1. Register as a Customer")
        print("2. View Available Services")
        print("3. Search for Service Providers")
        print("4. Book a Service")
        print("5. View My Bookings")
        print("6. Cancel a Booking")
        print("7. Update Personal Information")
        print("8. Return to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            register_customer()

        elif choice == "2":
            view_available_services()

        elif choice == "3":
            search_providers()

        elif choice == "4":
            book_service()

        elif choice == "5":
            view_customer_bookings()

        elif choice == "6":
            cancel_booking()

        elif choice == "7":
            update_customer()

        elif choice == "8":
            break

        else:
            print("Invalid choice")



def provider_menu():
    while True:
        print("\n========== SERVICE PROVIDER MENU ==========")
        print("1. Register as a Service Provider")
        print("2. Add a Service")
        print("3. View My Services")
        print("4. Update Service Price")
        print("5. View Received Bookings")
        print("6. Update Booking Status")
        print("7. Update Personal Information")
        print("8. Return to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            register_provider()

        elif choice == "2":
            add_provider_service()

        elif choice == "3":
            view_provider_services()

        elif choice == "4":
            update_service_price()

        elif choice == "5":
            view_provider_bookings()

        elif choice == "6":
            update_booking_status()

        elif choice == "7":
            update_provider()

        elif choice == "8":
            break

        else:
            print("Invalid choice")


def admin_menu():
    while True:
        print("\n========== ADMINISTRATOR MENU ==========")
        print("1. View All Customers")
        print("2. View All Service Providers")
        print("3. View All Service Categories")
        print("4. View All Bookings")
        print("5. Add Service Category")
        print("6. Return to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            admin.view_customers(customers)

        elif choice == "2":
            admin.view_providers(providers)

        elif choice == "3":
            admin.view_services(services)

        elif choice == "4":
            admin.view_bookings(bookings)

        elif choice == "5":
            add_service_category()

        elif choice == "6":
            break

        else:
            print("Invalid choice")

    print("\n========== CUSTOMER REGISTRATION ==========")

    name = input("Enter your name: ").strip()
    email = input("Enter your email: ").strip().lower()
    phone = input("Enter your phone number: ").strip()

    if not name or not email or not phone:
        print("All fields are required")
        return

    for customer in customers:
        if customer.email.lower() == email:
            print("A customer with this email already exists")
            return

    customer = Customer(name, email, phone)

    customers.append(customer)

    print("registered successfully")

def register_provider():
    print("\n========== PROVIDER REGISTRATION ==========")

    name = input("Enter your name: ").strip()
    email = input("Enter your email: ").strip().lower()
    phone = input("Enter your phone number: ").strip()
    location = input("Enter your location: ").strip()

    if not name or not email or not phone or not location:
        print("All fields are required")
        return

    for provider in providers:
        if provider.email.lower() == email:
            print("A provider with this email already exists")
            return

    provider = ServiceProvider(name, email, phone, location)

    providers.append(provider)

    print("Service provider registered successfully")


def add_service_category():
    print("\n========== ADD SERVICE CATEGORY ==========")

    name = input("Enter service name: ").strip()
    description = input("Enter service description: ").strip()

    if not name or not description:
        print("All fields are required")
        return

    service = Service(name, description)

    admin.add_service_category(services, service)