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


    


