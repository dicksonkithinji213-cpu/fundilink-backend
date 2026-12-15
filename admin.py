from user import User

class Admin(User):
    def __init__(self, name, email, phone):
        super().__init__(name, email, phone)
        self.role = "Admin"  #identify the administator role within the applicaton

    #how we view the registerd customers

    def view_customers(self, customers):
        if not customers:
            print("customer not registered")
        else:
            for customer in customers:
                customer.display_info()


    #view service providers

    def view_providers(self, providers):
        if not providers:
            print("service provider not registered")
        else:
            for provider in providers:
                provider.display_info()


    #view available services

    def view_services(self, services):
        if not services:
            print("no service available")
        else:
            for service in services:
                service.display_info()

    #view bookings

    def view_bookings(self, bookings):
        if not bookings:
            print("no bokings available")
        else:
            for booking in bookings:
                booking.display_info()

    #introduce new categories of services

    def add_service_category(self, services, service):
        for existing_service in services:
            if existing_service.name.lower() == service.name.lower(): #compare the new service name against existing service
                print("The service category already exists")
                return
            services.append(services)
            print("service category added")


        



           


