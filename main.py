from cli import customers, providers, services, provider_services, bookings
from cli import main_menu

from storage import load_customers, load_providers, load_services
from storage import load_provider_services, load_bookings

from storage import save_customers, save_providers, save_services
from storage import save_provider_services, save_bookings


load_customers(customers)
load_providers(providers)
load_services(services)
load_provider_services(providers, services, provider_services)
load_bookings(customers, provider_services, bookings)


main_menu()


save_customers(customers)
save_providers(providers)
save_services(services)
save_provider_services(provider_services)
save_bookings(bookings)