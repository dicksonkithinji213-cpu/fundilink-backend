class ProviderService:
    def __init__(self, provider, service, price):
        self.provider = provider
        self.service = service
        self.__price = price #private(encapsulation)

        for existing_service in self.provider.services:
            if existing_service.service == self.service:
                print("we already offer this service")
                self.__price = None
                return


        if price <= 0:
            print("invalid price")
            self.__price = None
            
        else:
            self.__price = price

        if self.__price is not None:
            self.provider.add_service(self)
            self.service.add_provider(self)



    @property
    def price(self): #getter methd
        return self.__price

    @price.setter
    def price(self, new_price):
        if new_price <= 0:
            print("price is invalid. price must be  a positive value")
        else:
            self.__price = new_price

    def display_info(self):
        print(f"Provider: {self.provider.name}")
        print(f"Service: {self.service.name}")
        print(f"Location: {self.provider.location}")
        print(f"Price: KES {self.price}")

    def __str__(self):
        return f"{self.provider.name} - {self.service.name} - {self.provider.location} - KES {self.price}"







