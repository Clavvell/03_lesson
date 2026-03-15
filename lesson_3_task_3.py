from address import Address
from mailing import Mailing

to_addr = Address("123456", "Москва", "Ленина", "10", "45")
from_addr = Address("654321", "Санкт-Петербург", "Садовая", "5", "12")

shipment = Mailing(to_addr, from_addr, 550, "TRK998877")

print(shipment)