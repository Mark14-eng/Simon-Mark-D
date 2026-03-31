# ## practise if
# import random
# while True:
#      NUM=random.randint(0,100)
#      print("would you wannna play a game？you have several times to find the  whole number，which in 0~100")
#      t=0
#      while True:
#         try:
#           A = input("what's your guess:")
#           i = float(A)
#           t+=1
#           if NUM<i:
#             print("too big,try again")
#           elif NUM>i:
#             print("too small,try again")
#           else:
#              if t<=6:
#                 print(f"you are win!you just try...eh..{t} times!,great job!")
#              elif t<=10:
#                 print(f"you are win!you just try...oh..{t} times!,good work but try your best again!")
#              else:
#                  print(f"ARE YOU KIDDING ME? you have try {t} times!")
#              break
#         except ValueError:
#            print("no joking,please input the whole number")
#      choice=input("\n Do you wanna to play again? input'yes'to start again,others to esc." )
#      if choice!="yes":
#        print("Have a nice day!")
#        break

###practise 5.11
# number=list(range(1,9))
# for num in number:#这里相当于给列表中的元素接出来，变成可以比较的数字“遍历列表！”
#   if num==1:
#      print(f"{num}st")
#   elif num==2:
#      print(f"{num}nd")
#   elif num==3:
#      print(f"{num}rd")
#   else:
#     print(f"{num}th")
###practise 5.6
# while True:
#   try:
#     age=float(input("what's your age?"))
#     break
#   except ValueError:
#     print("you can just input numbers")
# if 2<=age<=4:
#       print("u'r just a little baby")
# elif 4<age<=13:
#       print("just a kid")
# elif 13<age<=18:
#       print("teenager you are")
# elif 18<age<=65:
#       print("middle age ren")
# elif 65<age:
#       print("old man“)
# else:
#       print("no kidding me please")
#if @ tackle the list:
import time
t=0
topping_dict={1:"Ham",2:"Pineapple",3:"Parmigiano",4:"Reggiano",5:"Pepperoni",6:"Tomato",7:"Basil"}
print("you have large kinds of requested_toppings to add,\nyou can choose:(1)Ham,"
      "(2)Pineapple,(3)Parmigiano,"
      "(4)Reggiano,(5)Pepperoni,(6)Tomato,(7)Basil,\nJUST INPUT THE NUM!")
while True:
    print("="*50)
    print("you can choose the topping in this bar")
    print("you can choose:")
    for num,topping in topping_dict.items():
        print(f"({num}){topping}")##利用上述的配对映射选出合适的数字，项目名称
    try:
        user_input=input("say what's your want to add,just like:1,2,4,5,at list one but not beyond 4")
        input_nums=[int(x.strip())for x in user_input.split(",") if x.strip().isdigit()]
##筛选器选择数字尤为重要。过滤input里的数字
        selected_nums=[num for num in input_nums if 1<=num<=7]
        if not selected_nums:
            print("not a efficient choice")
        else:
            selected_toppings=[topping_dict[num] for num in selected_nums]
            print(f"you have chosen:{','.join(selected_toppings)}")
            print("that will be done! wait a minute!")
            break
    except ValueError:
        print("please give the real numbers")
print("Making your pizza")
dot_num = 5
c=0
while True:
    if t<3:
      for _ in range(dot_num):
        print(".",end="",flush=True)
        time.sleep(1)
        c+=1
        if c==5:
         print("\b"*dot_num, end="",flush=True)
         time.sleep(0.5)
         t+=1
         c=0
    else:
        break
print("\nhere is your pizza! Have a nice day!")


