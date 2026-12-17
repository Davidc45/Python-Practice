class Car:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
        self.odometer = 0

    def get_description(self):
        """Return a neatly formatted descriptive name"""
        long_name = f"{self.year} {self.make} {self.model}"
        return long_name.title()
    def read_odometer(self):
        print(f"This car has {self.odometer} miles. ")

    def update_odometer(self, mileage):
        if self.odometer > mileage:
            return print("YOU CAN'T ROLL BACK AN ODOMETER")
        else:
            self.odometer = mileage
        
        
        

my_car = Car('toyota', 'prius', '2016')

print(my_car.get_description())
my_car.read_odometer()

my_car.odometer = 23 
my_car.read_odometer()

my_car.update_odometer(37)
my_car.read_odometer()

my_car.update_odometer(22)

class Battery: 
    def __init__(self, battery_size = 40):
        self.battery_size = battery_size

    def describe_battery(self):
        print(f"This car has a {self.battery_size}--kWh battery.")

class ElecticCar(Car):
    """Represent aspects of a car, specific to electric vehicles"""
    def __init__(self, make, model, year):
        """Initialize attributes of the parent class"""
        super().__init__(make,model,year)
        self.battery = Battery()

my_leaf = ElecticCar('nissan', 'leaf', 2024)
print(my_leaf.get_description())
my_leaf.battery.describe_battery()