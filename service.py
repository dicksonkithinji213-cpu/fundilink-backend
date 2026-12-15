class Service:
    def __init__(self, name, description):
        self.name = name
        self.description = description
        self.providers = []#many>many

    def add_provider(self,provider):
        self.providers.append(provider)

    def display_info(self):#Polymorphism(we are calling dif obj with' them sharing same P-cl)
        print(f"service: {self.name}")
        print(f"Description: {self.description}")

    def display_providers(self):
        if not self.providers:
            print("No provider for this service")
        else:
            for provider in self.providers:
                print(provider)






