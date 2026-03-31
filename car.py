class Car:
       def __init__(self,make,modle,year):
           self.make=make
           self.modle=modle
           self.year=year
           self.odometer_reading = 0

       def odometer_update(self,mileage):
            if mileage >= self.odometer_reading:
                self.odometer_reading=mileage
                print(f"this car has already {self.odometer_reading} miles on it")
            else:
                print("you can't roll back it !")
       def  odometer_increment(self,mile):
            self.odometer_reading+=mile
       def odometer_rd(self):
            print(f"this car has already {self.odometer_reading} miles on it")
       def get_descriptive_name(self):
           long_name=f"my car : {self.year} {self.make} {self.modle}"
           return long_name.title()
       def engine_print(self):
           print("this is an aoto_gas engine ")


class ElectricCar(Car):
    def __init__(self,make,modle,year):
        super().__init__(make,modle,year)###直接调用父类的属性
        self.battery_size = 40

    def describe_battery(self):
        print(f"this car has a {self.battery_size}--kwh battery")

    def engine_print(self):
        print("this car has no engine")

