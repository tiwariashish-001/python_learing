class car:
    def __init__(self,brand,name):
        self.name=name
        self.__brand=brand

    def full_name(self):
        print(f"{self.__brand}  {self.name}")

    def get_brand(self):
        return self.__brand

    def fuel_type(self):
        return "diesel"

class Electriccar(car):
    def __init__(self,brand,name,battery):
        super().__init__(brand,name)
        self.battery=battery

    def fuel_type(self):
            return "ev"
    
car1=car("maruti","baleno")
car2=Electriccar("tesla","m","30kwh")

print(car1.fuel_type())
print(car2.fuel_type())
