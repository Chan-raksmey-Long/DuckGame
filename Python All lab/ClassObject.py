# Base Class
class Product:
    def __init__(self, brand, model, code, price):
        self.brand = brand
        self.model = model
        self.code = code
        self.price = price

    def display(self):
        print(f"Brand: {self.brand}")
        print(f"Model: {self.model}")
        print(f"Code: {self.code}")
        print(f"Price: ${self.price}")
        print("-" * 30)


# Washing Machine
class WashingMachine(Product):
    def __init__(self, brand, model, capacity, code, price):
        super().__init__(brand, model, code, price)
        self.capacity = capacity

    def display(self):
        print("Washing Machine")
        super().display()
        print(f"Capacity: {self.capacity} kg")
        print("=" * 30)


# Kettle
class Kettle(Product):
    def __init__(self, brand, model, liters, code, price):
        super().__init__(brand, model, code, price)
        self.liters = liters

    def display(self):
        print("Kettle")
        super().display()
        print(f"Capacity: {self.liters} L")
        print("=" * 30)


# Backpack
class Backpack(Product):
    def __init__(self, brand, model, size, code, price):
        super().__init__(brand, model, code, price)
        self.size = size

    def display(self):
        print("Backpack")
        super().display()
        print(f"Size: {self.size} L")
        print("=" * 30)


# Sheep
class Sheep(Product):
    def __init__(self, breed, age, color, code, price):
        super().__init__(breed, "Sheep", code, price)
        self.age = age
        self.color = color

    def display(self):
        print("Sheep")
        super().display()
        print(f"Age: {self.age}")
        print(f"Color: {self.color}")
        print("=" * 30)


# Electric Shaver
class ElectricShaver(Product):
    def __init__(self, brand, model, color, code, price):
        super().__init__(brand, model, code, price)
        self.color = color

    def display(self):
        print("Electric Shaver")
        super().display()
        print(f"Color: {self.color}")
        print("=" * 30)


# Car
class Car(Product):
    def __init__(self, brand, model, year, code, price):
        super().__init__(brand, model, code, price)
        self.year = year

    def display(self):
        print("Car")
        super().display()
        print(f"Year: {self.year}")
        print("=" * 30)


# Create Objects

LG_washer = WashingMachine("Haier", "SuperClean", 20, "WM010", 1500)
Samsung_washer = WashingMachine("Panasonic", "EcoWash", 15, "WM011", 1000)
TCL_washer = WashingMachine("Sharp", "QuickWash", 12, "WM012", 850)

Bosch_kettle = Kettle("Midea", "HeatPro", 1.8, "KT010", 90)
Philips_kettle = Kettle("Xiaomi", "SmartBoil", 1.6, "KT011", 75)
Tefal_kettle = Kettle("Sony", "FastHeat", 1.4, "KT012", 65)

Nike_backpack = Backpack("Gucci", "Travel X", 22, "BP010", 120)
Adidas_backpack = Backpack("LV", "Classic Pro", 28, "BP011", 150)
Puma_backpack = Backpack("Chanel", "Urban Bag", 32, "BP012", 180)

Marino_sheep = Sheep("Merino", 4, "Gray", "SP010", 350)
Suffolk_sheep = Sheep("Texel", 2, "White", "SP011", 280)
Dorset_sheep = Sheep("Hampshire", 3, "Black", "SP012", 260)

Braun_shaver = ElectricShaver("Remington", "Smooth X", "Red", "ES010", 140)
Philips_shaver = ElectricShaver("Kemei", "UltraCut", "White", "ES011", 110)
Panasonic_shaver = ElectricShaver("Nova", "Turbo5", "Green", "ES012", 95)

Lamborghini_car = Car("BMW", "M8", 2022, "CR010", 180000)
Ferrari_car = Car("Mercedes", "AMG GT", 2021, "CR011", 170000)
Porsche_car = Car("Audi", "R8", 2023, "CR012", 200000)


# Display Objects

LG_washer.display()
Samsung_washer.display()
TCL_washer.display()

Bosch_kettle.display()
Philips_kettle.display()
Tefal_kettle.display()

Nike_backpack.display()
Adidas_backpack.display()
Puma_backpack.display()

Marino_sheep.display()
Suffolk_sheep.display()
Dorset_sheep.display()

Braun_shaver.display()
Philips_shaver.display()
Panasonic_shaver.display()

Lamborghini_car.display()
Ferrari_car.display()
Porsche_car.display()