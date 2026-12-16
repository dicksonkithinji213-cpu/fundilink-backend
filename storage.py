import json
from customer import Customer
from provider import ServiceProvider
from service import Service
from provider_service import ProviderService
from booking import Booking


def save_customers(customers):
    customer_data = []

    for customer in customers:
        customer_data.append({
            "name": customer.name,
            "email": customer.email,
            "phone": customer.phone
        })

    with open("data/customers.json", "w") as file:
        json.dump(customer_data, file, indent=4)

def save_providers(providers):
    provider_data = []

    for provider in providers:
        provider_data.append({
            "name": provider.name,
            "email": provider.email,
            "phone": provider.phone,
            "location": provider.location
        })

    with open("data/providers.json", "w") as file:
        json.dump(provider_data, file, indent=4)

def save_services(services):
    service_data = []

    for service in services:
        service_data.append({
            "name": service.name,
            "description": service.description
        })

    with open("data/services.json", "w") as file:
        json.dump(service_data, file, indent=4)

def save_provider_services(provider_services):
    offering_data = []

    for offering in provider_services:
        offering_data.append({
            "provider_email": offering.provider.email,
            "service_name": offering.service.name,
            "price": offering.price
        })

    with open("data/provider_services.json", "w") as file:
        json.dump(offering_data, file, indent=4)

def save_bookings(bookings):
    booking_data = []

    for booking in bookings:
        booking_data.append({
            "customer_email": booking.customer.email,
            "provider_email": booking.provider.email,
            "service_name": booking.provider_service.service.name,
            "date": booking.date,
            "price": booking.price,
            "status": booking.status
        })

    with open("data/bookings.json", "w") as file:
        json.dump(booking_data, file, indent=4)


def load_customers(customers):
    with open("data/customers.json", "r") as file:
        customer_data = json.load(file)

    for data in customer_data:
        customer = Customer(
            data["name"],
            data["email"],
            data["phone"]
        )

        customers.append(customer)

def load_providers(providers):
    with open("data/providers.json", "r") as file:
        provider_data = json.load(file)

    for data in provider_data:
        provider = ServiceProvider(
            data["name"],
            data["email"],
            data["phone"],
            data["location"]
        )

        providers.append(provider)


def load_services(services):
    with open("data/services.json", "r") as file:
        content = file.read()

    if not content.strip():
        return

    service_data = json.loads(content)

    for data in service_data:
        service = Service(
            data["name"],
            data["description"]
        )

        services.append(service)

def load_provider_services(providers, services, provider_services):
    with open("data/provider_services.json", "r") as file:
        offering_data = json.load(file)

    for data in offering_data:
        for provider in providers:
            if provider.email == data["provider_email"]:

                for service in services:
                    if service.name == data["service_name"]:

                        offering = ProviderService(
                            provider,
                            service,
                            data["price"]
                        )

                        if offering.price is not None:
                            provider_services.append(offering)


def load_bookings(customers, provider_services, bookings):
    with open("data/bookings.json", "r") as file:
        booking_data = json.load(file)

    for data in booking_data:
        for customer in customers:
            if customer.email == data["customer_email"]:

                for offering in provider_services:
                    if offering.provider.email == data["provider_email"] and offering.service.name == data["service_name"]:

                        booking = Booking(
                            customer,
                            offering,
                            data["date"]
                        )

                        booking.price = data["price"]
                        booking.status = data["status"]

                        bookings.append(booking)