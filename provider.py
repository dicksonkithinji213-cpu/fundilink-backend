from user import User

class ServiceProvider(User):
        def __init__(self, name, email, phone, location):
            super().__init__(name, email, phone)
            self.location = location
            self.services = []
            self.bookings = []

        def add_service(self, service):
            self.services.append(service) #provider can offer multiple services

        def add_booking(self, booking):
            self.bookings.append(booking)

        def display_services(self):
            if not self.services:
                print("No services registered")
            else:
                for service in self.services:
                    print(service)

        def display_bookings(self):
            if not self.bookings:
                print("No bookings received")
            else:
                for booking in self.booking:
                    print(booking)
