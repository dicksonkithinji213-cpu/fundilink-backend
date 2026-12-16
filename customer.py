from user import User


class Customer(User):
    def __init__(self, name, email, phone):
        super().__init__(name, email, phone)
        self.bookings = []

    def book_service(self, booking):
        self.bookings.append(booking)