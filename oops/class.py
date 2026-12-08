class car:
    def __init__(self,brand,name):
        self.name=name
        self.__brand=brand

    def full_name(self):
        print(f"{self.brand}  {self.name}")

    def get_brand(self):
        return self.__brand

class Electriccar(car):
    def __init__(self,brand,name,battery):
        super().__init__(brand,name)
        self.battery=battery
    
car1=car("maruti","baleno")
car2=Electriccar("tesla","m","30kwh")

print(car1.get_brand())
