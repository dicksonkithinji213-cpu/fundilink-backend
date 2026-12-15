class Booking:
    def __init__(self, customer, provider_service, date):
        self.customer = customer
        self.provider_service = provider_service
        self.provider = provider_service.provider
        self.date = date
        self.price = provider_service.price
        self.__status = "Pending"

        self.customer.book_service(self)
        self.provider.add_booking(self)#add boking to provider booking list

    @property
    def status(self):
        return self.__status

    @status.setter
    def status(self, new_status):
        if new_status in ["Pending", "Confirmed", "Completed", "Cancelled"]:
            self.__status = new_status
        else:
            print("Invalid booking status")

    def display_info(self):
        print(f"Customer: {self.customer.name}")
        print(f"Provider: {self.provider.name}")
        print(f"Service: {self.provider_service.service.name}")
        print(f"Location: {self.provider.location}")
        print(f"Date: {self.date}")
        print(f"Price: KES {self.price}")
        print(f"Status: {self.status}")

    def __str__(self):
        return f"{self.customer.name} - {self.provider_service.service.name} - {self.provider.name} - KES {self.price} - {self.status}"


    


