#基本函数的应用
import re
from datetime import datetime
now=datetime.now()
hour=now.hour
if 6<=hour<=10:
    time=("moning")
elif 10<hour<=13:
    time=("noon")
elif 13<hour<=17:
    time=("afternoon")
elif 17<hour<=18:
    time=("evening")
elif 18<hour<=22:
    time=("night")
else:
    time=("midnight")
name=input("what's your name?")

def greet_user(name,time):####定义一个函数
 while True:
        if not re.findall(r'^[a-zA-Z]+$',name):###这里利用到一个返回列表的知识，如果匹配内容则输出字符串，否则输出空列表而非错误的值
           print("you can only input the letter" )
           name=input("please input again")
        else:
         print (f"have a good {time},{name}!")
         break

greet_user(name,time)####执行这个么个二元函数

##调用实参
import re

def animals_style():
    while True:
        name = input("what's your animals")###这里不要手欠打逗号“,”会变成元组
        style = input("what's the style of it")###input需要重复调用时候，尽量放在while里面if/try上面
        if re.findall(r'^[a-zA-Z]+$',name) and re.findall(r'^[a-zA-Z]+$',style):
             print(f"you have got a {name},which is a {style} one!")
             break
        else:
             print("you only can input the letter,please input again")

animals_style() ###有传参的必要时再传，否则前后都有赋值，函数会崩溃

##使用任意数量的实参
def make_pizza(size,*toppings):###加*是让这个形参可以接受任何位置和数量的实参
    toppings_str=', '.join(toppings)###这一句是让打包的元组变成松散的字符串
    print(f"here is your pizza which is {size} inch and the {toppings_str} on the top")
make_pizza(16,"mushroom","cheese","ham")

##关键字实参:

a,b=input("what the animal do i need and named,please write type,name").split(',')###split返回的是列表,有类型转换用map
def describe_pet(animal_type,pet_name):
    print(f"I have a {animal_type},its name is {pet_name.title()}.")

describe_pet(animal_type =a, pet_name = b)

##默认值
def describe_pet(pet_name,animal_type='dog'):###带默认值的形参无需放在最前面，因为没有默认值的函数调用时要优先传值
    print(f"I have a {animal_type}, the name is {pet_name}.")

describe_pet(pet_name='pyy')
describe_pet(pet_name='huk',animal_type='cat')

##练习
def country_city(country_name,city_name):
    print(f"{country_name} is in {city_name}.")

country_city(country_name='USA',city_name='NewYork')
country_city(country_name='Japan',city_name='Kyoto')


##返回值---组装原理
def name_formatted(first_name,last_name):
    full_name=f"{first_name} {last_name}"###不是数字不能用数字运算
    return full_name.title()###让这个函数返回新的参量

musician = name_formatted('jax','turry')###如果直接打印函数，会出现函数内存地址*16进制，必须先调用
print(musician)

##可选函数实参
def name_formatted(first_name,last_name,mid_name=''):
    full_name = f"{first_name} {mid_name} {last_name}"
    return full_name.title()


musician = name_formatted('jax','turry')
print(musician)
man = name_formatted('pox','turry',mid_name='jax')###有默认值的变量调用的时候尽量关键字法
print(man)

###返回字典
def message_person(first_name,last_name,age=None):###选择性实参
    person={'first':first_name,'last':last_name}
    if age:###利用None相当于if中的 false，有值我就出，没有我就默认None
        person['age']=age
    return person

musician = message_person('jax','turry',age=45)
print(musician)

##想要返回什么，一定要知道这个组的组成格式再编排！！！

##练习2 while:
def name_formatted(first_name,last_name,mid_name):
    full_name=f"{first_name} {mid_name} {last_name}"
    return full_name.title()

while True:
    first_n=input("what is your first name?")
    mid_n=input("what is your mid name?,if you haven't got that,input None or none")
    if mid_n =="None"or"none":
        mid_n=""
    last_n=input("what is your last name?")
    if input("do you wanna quit,or you want to alter ,input:yes or other") == "yes":
     break

name=name_formatted(first_n, last_n, mid_name=mid_n)
print(f"{name},hello")
##列表传递
def user_name(names):
    for name in names:###只能带入遍历的字典里的值否则字典会被带入
        msg=f"hello, {name.title()}"
        print(f"{msg}",end="! ")

username=['jax','marty','coco']###解决了一个位置只能放置一个量的痛点
user_name(username)

##修改列表
def print_modles(upprint_designs,complete_modles):
    while upprint_designs:
        current_design = upprint_designs.pop()###pop用于移除并且输出列表中的第一个元素，pop(n)可以返回特定位置的元素
        print(f"print modle:{current_design}")
        complete_modles.append(current_design)


def show_copleted_modles(complete_modles):
    print("\nThe follow modle have been printed:")
    for complete_modle in complete_modles:
        print(complete_modle)


upprint_designs=['phone case','robot pendant','decahedron']
complete_modles=[]
print_modles(upprint_designs,complete_modles)
show_copleted_modles(complete_modles)

##如果想要创建函数副本，写upprint_designs[:]即可，不会对原函数改动

##练习8.10
import time
t=0
def msg(send_msg,sent_msg):
    while send_msg:
        msg1=send_msg.pop()
        print(f"we need send{msg1}")
        sent_msg.append(msg1)

send=['we need send this  mseeage','we need cooperate','if you have receive please input yes,instead,other']
sent_msg=[]
msg(send,sent_msg)
bull=input("do you receive it?" )
dot_num = 5
c=0
while True:
  if t<3 and bull == "yes":
     for _ in range(dot_num):
           print(".",end="",flush=True)
           time.sleep(1)
           c+=1
     if c==5:
           print("\b"*dot_num, end="",flush=True)
           time.sleep(0.5)
           t+=1
           c=0
           print("great! stay touch")
  else:
     break

##任意数量的实参传递:
cos_top=[]
def make_pizza(*toppings):###*本身是打包任意数量的参数变成一个元组，遍历的时候不用再加
    global cos_top        ###全局变量组合和全添加///遍历与append逐个添加作用可见一斑
    cos_top.extend(toppings)
    print(cos_top)
    for topping in toppings:
        print(topping)

make_pizza('pepproni')
make_pizza('mushroom','green peppers','cheese')


##练习8.14
def car_style(name,outstyle,colour='bule',two_package=True):
    print("you can input to choose your car colour: ")
    while True:
        co = input("please input:\nblue=b\nred=rd\nblack=bk")
        if co in ["b","rd","bk"]:
           colour_cos=co
           break
        else:
            print("please input the right colour code")
    if colour_cos== "b":
         colour="blue"
    elif colour_cos=="rd":
         colour="red"
    elif colour_cos=="bk":
         colour="black"
    tw=input("do you wannna the two_package,please input'yes',instead ,others")
    if tw!="yes":
        two_package=False

    print(f"you will buy a {name},with {outstyle},a {colour} one ,have got the two_package:{two_package}")

car_style('subaru','outback',colour='bule',two_package=True)


