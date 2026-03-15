from smartphone import Smartphone

catalog = [
    Smartphone("Apple", "iPhone 15", "+79111111111"),
    Smartphone("Samsung", "Galaxy S24", "+79222222222"),
    Smartphone("Xiaomi", "14 Ultra", "+79333333333"),
    Smartphone("Google", "Pixel 8", "+79444444444"),
    Smartphone("Huawei", "P60 Pro", "+79555555555")
]

for smartphone in catalog:
    print(f"{smartphone.brand} - {smartphone.model} . {smartphone.phone_number}")