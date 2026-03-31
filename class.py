###类的创建和作用
# class Dog:
#      def __init__(self,name,age):###self 放在最前面，因为是只想实例本身的引用
#       self.name=name
#       self.age=age
#      def sit(self):
#         print("I'm sit down")
#
#      def roll_over(self):
#         print("I'm rolling over")
#
#      def stand(self):
#          print("I'm stand out")
#
#
# my_dog=Dog('Bruce',6)
# print(f"My dog name is {my_dog.name },he is {my_dog.age}years old")
# my_dog.sit()
# my_dog.roll_over()
#
# your_dog=Dog('rock',2)
# print(f"you have a little dog,only 2 yers old ,named {your_dog.name}")
# your_dog.stand()

# class Restaurant:
#     def __init__(self,name,cuisine_type):
#         self.name=name###类一定要初始化，对于类而言，实例+属性存到自己的属性里
#         self.cuisine_type=cuisine_type
#
#     def on_business(self):
#         print("we are on business")
#
# my_restaurant=Restaurant("marriao","French")
# print(f"we are a huge reataurant named{my_restaurant.name},with a greet {my_restaurant.cuisine_type} food")
# my_restaurant.on_business()

# class Car:
#     def __init__(self,make,modle,year):###函数是函数，类是类，self是self
#           self.make=make
#           self.modle=modle
#           self.year=year
#     def get_descriptive_name(self):
#         long_name=f"my car : {self.year} {self.make} {self.modle}"
#         return long_name.title()
#
# my_new_car=Car('Audi','A4l',2013)
# print(my_new_car.get_descriptive_name())

###给函数指定默认值并修改添加属性:
# class Car:
#        def __init__(self,make,modle,year):###函数是函数，类是类，self是self
#            self.make=make
#            self.modle=modle
#            self.year=year
#            self.odometer_reading=0
#        def odometer_rd(self):
#            print(f"this car has already {self.odometer_reading} miles on it")
#        def get_descriptive_name(self):
#            long_name=f"my car : {self.year} {self.make} {self.modle}"
#            return long_name.title()
#
#
# my_new_car=Car('Audi','A4l',2013)
# print(my_new_car.get_descriptive_name())
# my_new_car.odometer_reading=23
# my_new_car.odometer_rd()###变量访问才加()
# my_new_car.type="fuel powered"
# print(my_new_car.type)

#通过方法修改属性:
# class Car:
#        def __init__(self,make,modle,year):
#            self.make=make
#            self.modle=modle
#            self.year=year
#            self.odometer_reading = 0
#
#        def odometer_update(self,mileage):
#          if mileage >= self.odometer_reading:
#            self.odometer_reading=mileage
#            print(f"this car has already {self.odometer_reading} miles on it")
#          else:
#            print("you can't roll back it !")
#
#        def get_descriptive_name(self):
#            long_name=f"my car : {self.year} {self.make} {self.modle}"
#            return long_name.title()
#
# my_new_car=Car('Audi','A4l',2013)
# print(my_new_car.get_descriptive_name())
# my_new_car.odometer_update(23)

###通过方法对对象的值递增:
# class Car:
#        def __init__(self,make,modle,year):
#            self.make=make
#            self.modle=modle
#            self.year=year
#            self.odometer_reading = 0
#        def odometer_update(self,mileage):
#             if mileage >= self.odometer_reading:
#                 self.odometer_reading=mileage
#                 print(f"this car has already {self.odometer_reading} miles on it")
#             else:
#                 print("you can't roll back it !")
#        def  odometer_increment(self,mile):
#             self.odometer_reading+=mile
#        def odometer_rd(self):
#             print(f"this car has already {self.odometer_reading} miles on it")
#        def get_descriptive_name(self):
#            long_name=f"my car : {self.year} {self.make} {self.modle}"
#            return long_name.title()
#
# my_used_car=Car('subaru','outback',2012)
# print(my_used_car.get_descriptive_name())
# my_used_car.odometer_update(23_500)
# my_used_car.odometer_rd###此处只需要方法，带入值不需要方法名内部()
#
# my_used_car.odometer_increment(100)
# my_used_car.odometer_rd()
#练习9.4:
# import random
# class Restaurant:
#     def __init__(self,name,cuisine_type):
#         self.name=name
#         self.cuisine_type=cuisine_type
#         self.set_number=0
#
#     def on_business(self):
#         print("we are on business")
#     def set_number_served(self,num):
#         if num>=self.set_number:
#            self.set_number=num
#
#         else:
#             print("Don't roll back the number!")
#     def incrtement_number_served(self):
#         self.set_number+=random.randint(50,100)
#     def number_served_read(self):
#         print(f"today,we have {self.set_number} receptionists")
#
# my_restaurant=Restaurant("marriao","French")
# print(f"we are a huge reataurant named{my_restaurant.name},with a greet {my_restaurant.cuisine_type} food")
# my_restaurant.on_business()
# my_restaurant.incrtement_number_served()
# my_restaurant.number_served_read()

#练习9.3 & 9.5:
# from datetime import datetime
# now=datetime.now()
# hour=now.hour
# if 6<=hour<=10:
#     time=("moning")
# elif 10<hour<=13:
#     time=("noon")
# elif 13<hour<=17:
#     time=("afternoon")
# elif 17<hour<=18:
#     time=("evening")
# elif 18<hour<=22:
#     time=("night")
# else:
#     time=("midnight")
# l_times=0
# class User:
#
#     def __init__(self,first_name,last_name,account_nature):
#         self.first_name=first_name
#         self.last_name=last_name
#         self.account_nature=account_nature
#         self.l_times=0
#
#     def describe_users(self):
#         the_name=f'{self.first_name} {self.last_name}'
#         return the_name.title()
#
#     def greet_users(self):
#         print(f"hello,have a good {time},{self.describe_users()}")
#     def increment_login_attempts(self):
#            self.l_times+=1
#
# the_login_import=0
# the_user_208787883 = User("mark", "white", "normal")
# while True:
#     user_input=input("please write your password")
#     if user_input=="Madonglin2006!":
#         the_user_208787883.greet_users()
#         break
#     else:
#         print(" WRONG PASSWORD,please input again!")
#         the_user_208787883.increment_login_attempts()
#         print(f"you have input {l_times} times")

###继承用来快速编辑特殊的类:
# class Car:
#        def __init__(self,make,modle,year):
#            self.make=make
#            self.modle=modle
#            self.year=year
#            self.odometer_reading = 0
#        def odometer_update(self,mileage):
#             if mileage >= self.odometer_reading:
#                 self.odometer_reading=mileage
#                 print(f"this car has already {self.odometer_reading} miles on it")
#             else:
#                 print("you can't roll back it !")
#        def  odometer_increment(self,mile):
#             self.odometer_reading+=mile
#        def odometer_rd(self):
#             print(f"this car has already {self.odometer_reading} miles on it")
#        def get_descriptive_name(self):
#            long_name=f"my car : {self.year} {self.make} {self.modle}"
#            return long_name.title()
#
#
# class ElectricCar(Car):
#     def __init__(self,make,modle,year):
#         super().__init__(make,modle,year)###直接调用父类的属性
#         self.battery_size = 40
#
#     def describe_battery(self):
#         print(f"this car has a {self.battery_size}--kwh battery")
#
#
# my_used_car=Car('subaru','outback',2012)
# print(my_used_car.get_descriptive_name())
# my_used_car.odometer_update(23_500)
# my_used_car.odometer_rd###此处只需要方法，带入值不需要方法名内部()
#
# my_used_car.odometer_increment(100)
# my_used_car.odometer_rd()
#
# my_leaf= ElectricCar('nissan','leaf',2022)
# print(my_leaf.get_descriptive_name())
# my_leaf.describe_battery()

###重写父类:
# class Car:
#        def __init__(self,make,modle,year):
#            self.make=make
#            self.modle=modle
#            self.year=year
#            self.odometer_reading = 0
#
#        def odometer_update(self,mileage):
#             if mileage >= self.odometer_reading:
#                 self.odometer_reading=mileage
#                 print(f"this car has already {self.odometer_reading} miles on it")
#             else:
#                 print("you can't roll back it !")
#        def  odometer_increment(self,mile):
#             self.odometer_reading+=mile
#        def odometer_rd(self):
#             print(f"this car has already {self.odometer_reading} miles on it")
#        def get_descriptive_name(self):
#            long_name=f"my car : {self.year} {self.make} {self.modle}"
#            return long_name.title()
#        def engine_print(self):
#            print("this is an aoto_gas engine ")
#
#
# class ElectricCar(Car):
#     def __init__(self,make,modle,year):
#         super().__init__(make,modle,year)###直接调用父类的属性
#         self.battery_size = 40
#
#     def describe_battery(self):
#         print(f"this car has a {self.battery_size}--kwh battery")
#
#     def engine_print(self):
#         print("this car has no engine")
#
# my_leaf= ElectricCar('nissan','leaf',2022)
# print(my_leaf.get_descriptive_name())
# my_leaf.describe_battery()
# my_leaf.engine_print()

###组合:
# class Car:
#        def __init__(self,make,modle,year):
#            self.make=make
#            self.modle=modle
#            self.year=year
#            self.odometer_reading = 0
#        def odometer_update(self,mileage):
#             if mileage >= self.odometer_reading:
#                 self.odometer_reading=mileage
#                 print(f"this car has already {self.odometer_reading} miles on it")
#             else:
#                 print("you can't roll back it !")
#        def  odometer_increment(self,mile):
#             self.odometer_reading+=mile
#        def odometer_rd(self):
#             print(f"this car has already {self.odometer_reading} miles on it")
#        def get_descriptive_name(self):
#            long_name=f"my car : {self.year} {self.make} {self.modle}"
#            return long_name.title()
#
#
# class battery:
#     def __init__(self,size=40):
#         self.size=size
#
#     def describe_battery(self):
#         print(f"we have {self.size} size battery")
#
# class ElectricCar(Car):
#     def __init__(self,make,modle,year):
#         super().__init__(make,modle,year)###直接调用父类的属性
#         self.battery=battery()
#
#
# my_leaf=ElectricCar('toyota','leaf',2021)
# my_leaf.battery.describe_battery()
# print(my_leaf.get_descriptive_name())

###练习9.6:
# import random
# class Restaurant:
#     def __init__(self,name,cuisine_type):
#         self.name=name
#         self.cuisine_type=cuisine_type
#         self.set_number=0
#
#     def on_business(self):
#         print("we are on business")
#     def set_number_served(self,num):
#         if num>=self.set_number:
#            self.set_number=num
#
#         else:
#             print("Don't roll back the number!")
#     def incrtement_number_served(self):
#         self.set_number+=random.randint(50,100)
#     def number_served_read(self):
#         print(f"today,we have {self.set_number} receptionists")
#
# class Icecream_stand(Restaurant):
#     def __init__(self,name,cuisine_type):
#         super().__init__(name,cuisine_type)###继承父类再插入新类
#         self.flavours= ["straberry","apple","chololate"]###添加的地方可以直接是列表
#
#     def flavours_list(self):
#          print("we have "+", ".join(self.flavours)+" on sale")
#
#
# my_restaurant=Restaurant("marriao","French")
# print(f"we are a huge reataurant named{my_restaurant.name},with a greet {my_restaurant.cuisine_type} food")
# my_restaurant.on_business()
# my_restaurant.incrtement_number_served()
# my_restaurant.number_served_read()
# icecream_shop=Icecream_stand("little ice shop","icecream shop")
# icecream_shop.flavours_list()

###练习9.8:
# class Admin:


###导入类
##借调import.class.practice的类：
from car import Car
from car import ElectricCar###别担心，报错是bug

my_car=Car("bwm","x3",2020)
print(my_car.get_descriptive_name())
my_leaf= ElectricCar('nissan','leaf',2022)
print(my_leaf.get_descriptive_name())
my_leaf.describe_battery()
my_leaf.engine_print()