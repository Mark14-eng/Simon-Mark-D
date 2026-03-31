###使用列表：
# alien_0={'color':'green','points':5}
# print(alien_0['color'])
# new_points=alien_0['color']
# print(f"you have got {new_points}points!" )
###添加键值对：
alien_0={}
input=input("what's the position? please input the X,Y")
X,Y =map(float,[s.strip() for s in input.split(',')])###利用map定位删除输入的对值
alien_0['x_position']=X
alien_0['y_position']=Y
print(alien_0['x_position'])
print(f"{alien_0}")
###删除键值对：
# alien_1={'color':'yello','point':3}
# del alien_1['color']
# print(f"{alien_1}")
###遍历字典:
# alien_1={'color':'yello','point':3}
# the_tip = alien_1.get('speed','no recording value')###取得get值;默认值(没有就是none防止报错),与之对应的是方括号字典+[所得目标]
# print(the_tip)

# alien_1={'color':'yello','point':3,'strength':'normal'}
# for k,v in alien_1.items():###必须携带方法名,这里打包成一个元组(a,b),否则无法取得多变量///除此之外还有.zip()可以同时包含列表元组字符串
#     print(f"\nkey:{k}")
#     print(f"value:{v}")
#     print(f"这是一个{k}分别是{v}的外星人")###这里有几组就会出现几次print组合

# alien_1={'color':'yello','point':3,'strength':'normal'}
# for k in alien_1.keys():###可以单独遍历keys和values,改打包名
    #print(f"我们已经掌握了他的:{k}",end=",")###显然要想不让他提取一次一次执行一次print就要合并打包
    ###打包三种方法join//for//end=
# parts = [k for k in alien_1.keys()]
# sentence="我们已经掌握了他的"+",".join(parts)
# print(sentence)

# favourite_food={"Edward":"hambuger","Jen":"chips","phil":"chicken nuggets","sarah":"sandwich"}
# parts = [ name for name in sorted(favourite_food.keys())]
# sentence="we have interviewed the students:"+",".join(parts)
# print(sentence)
# parts = [ name for name in sorted(favourite_food.values())]
# sentence="they thinked ther favourite food are:"+",".join(parts)
# print(sentence)

# favourite_food={"Tom":"hamburger","Jerry":"fries","Lily":"pizza","Mike":"fried chicken",
#                 "Sam":"hamburger","John":"fries","Emma":"pizza",
#                 "David":"fried chicken","Grace":"nuggets","Ryan":"cheeseburger"}
# print("we have already know the food they like:" )
# for food in set(favourite_food.values()):###利用集合来缩减成不重复的的元素来快速提取有多少门类，并且可以调换引语和for位置防止不必要的print
#     print(food.title(),end=",")

#嵌套和随机生成在字典中的应用///三种range取数法，range(n);range(m,n);range(m,n,step)
# aliens=[]
# for alien_number in range(20,100):###这里是控制他执行了多少次for
#     alien_new={'color':'yello','point':3,'strength':'normal'}
#     aliens.append(alien_new)
#     print(aliens)

# import random###随机取选项的时候先定义random，再指定随机的列表，再设定重复生成的次数，range也是随机取数，random是随机取选项
# aliens=[]
# colors=["yello","green","black","blue"]
# strength=["easy","normal","hard","nightmare"]
# for alien_number in range(4,10):
#     alien_new = {'color': random.choice(colors), 'point': range(1,10), 'strength': random.choice(strength)}
#     print(alien_new)

#如果是单独想要有一个可以储存多个内容的字典，字典套列表可以直接用：
# favourite_language={"david":["python","c"],"mark":["c"],
#                      "viksen":["c++","python"],
#                     "black":["java"]}
# for k,v in favourite_language.items():
#  print(f"we interviewed the {k},who loves {v}")###如此方法避免不了[]b被录入在内，否则需要对v提取的列表解包
#
# favourite_language={"david":["python","c"],"mark":["c"],
#                      "viksen":["c++","python"],
#                     "black":["java"]}
# for k,v in favourite_language.items():
#     print(f"we interview the {k.title()},who loves")
#     for Value_rmb in v:
#         print(f"{Value_rmb}",end="\n")