Object-Oriented Programming Concepts

One-to-Many Relationship

In FundiLink, one customer can make multiple bookings, and one service provider can receive multiple bookings.

This is implemented in customer.py, provider.py and booking.py using lists to store booking objects.

Many-to-Many Relationship

A service provider can offer multiple services, and a service can be offered by multiple providers.

This is implemented through the ProviderService class in provider_service.py, which connects service providers to services and stores their individual prices.

Inheritance

The Customer, ServiceProvider and Admin classes inherit from the User parent class.

They inherit common attributes such as name, email and phone number while having their own specific attributes and methods.

Encapsulation

Encapsulation is demonstrated in provider_service.py and booking.py.

Service prices and booking statuses are stored using private attributes. Getters and setters are used to access, update and validate these attributes.

Data Management

JSON files are used to permanently store customers, providers, services, service offerings and bookings. The storage.py file handles saving and loading data.

Code Organization

The project is divided into separate Python files, making the code easier to understand, maintain and update.