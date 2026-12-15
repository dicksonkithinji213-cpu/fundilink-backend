class User:
        def __init__(self, name, email, phone):
            self.name = name
            self.email = email
            self.phone = phone

        def display_info(self):
            print(f"Name: {self.name}, Email: {self.email}, Phone: {self.phone}")