class Car:
    total_car = 0

    def __init__(self, brand, model):
       self.__brand = brand
       self.__model = model
       Car.total_car += 1

    def get_brand(self):
        return self.__brand + "!"
    
    def full_name(self):
        return  f"{self.__brand} {self.__model}"
    
    def full_type(self):
        return "petrol or diesel"
    
    @staticmethod
    def general_description():
        return "Car are mode of transportion"
    
    @property
    def model(self):
        return self.__model

class ElectricCar(Car):
    def __init__(self, brand, model, battery_size):
        super().__init__( brand, model)
        self.battery_size = battery_size

    def full_type(self):
        return "Electric charge"


# my_tesla = ElectricCar("Tesla", "model s", "85kwh")

# print(isinstance(my_tesla, Car))
# print(isinstance(my_tesla, ElectricCar))



# print(my_tesla.__brand)
# print(my_tesla.full_type())

# my_car = Car("Tata", "Safari")
# my_car.model = "city"
# Car("Tata", "Nexon")
# print(safari.full_type())

# print(my_car.general_description())
# print(Car.general_description())

# print(my_car.model())



class Battery:
    def battery_info(self):
        return "this is battery"

class Engine:
    def engine_info(self):
        return "this is engine"

class ElectricCarTwo(Battery, Engine, Car):
    pass

my_new_tesla = ElectricCarTwo("Tesla", "model S")

print(my_new_tesla.battery_info())
print(my_new_tesla.engine_info())





# my_car = Car("Toyota", "Corrola")
# print(my_car.brand)
# print(my_car.model)
# print(my_car.full_name())

# my_new_car = Car("Tata", "safari")
# print(my_new_car.model)