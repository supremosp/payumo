class Car_skgp:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year
    
    def display_car_skgp(self):
        print(self.brand, self.model, self.year)

car1_skgp = Car_skgp("Toyota", "Corolla", 2020)
car1_skgp.display_car_skgp()
