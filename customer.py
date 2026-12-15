from user import User

class Customer(User):
    def __init__(self, name, email, phone):
        super().__init__(name, email, phone)  #call the parent class constructor and initialize inherited attributes
        self.bookings = []

        def book_service(self, booking):
            self.bookings.append(booking)

            def display_bookings(self):
                if not self.bookings:
                    print("You have no bookings")
                else:
                    for booking in self.bookings:
                        print(booking)