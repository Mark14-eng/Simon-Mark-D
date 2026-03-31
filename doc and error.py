###检索文本:
# from pathlib import Path
# path = Path('text_pie.txt')
# contents = path.read_text()
# print(contents.rstrip())
#
#
###检索文件的各行:
# from pathlib import Path
# path = Path('text_pie.txt')
# contents = path.read_text()
#
# lines = contents.splitlines()
# for line in lines:
#     print(line)
#
#

###使用检索的内容:
# from pathlib import Path

# path = Path('text_pie.txt')
# contents = path.read_text()
#
# lines = contents.splitlines()
# pie_string = ''
# for line in lines:
#     pie_string += line
#
# print(pie_string)
# print(len(pie_string))

###访问内容的任意处:
# from pathlib import Path
#
# path = Path('text_pie.txt')
# contents = path.read_text()
#
# lines = contents.splitlines()
# pie_string = ''
# for line in lines:
#     pie_string += line.lstrip()###变成不再分割的列表
#
# print(f'{pie_string[:20]}...')


###筛选是否包含想要检索的内容:
# from pathlib import Path
# import time
#
# path = Path('text_pie.txt')
# contents = path.read_text()
#
# while True:
#      birthday = input("Enter your birthday!just like 20061104")
#      if birthday in contents:
#        print("conguatulations! your birthday is inclouded in the pie! lucky!")
#        if input("do you wannna esc,yes to break, others to try again.") == "yes":
#           break
#        else:
#           print("wait a second...")
#      else:
#         print("oh...sorry,yourbirthday is not in the pie")
#      if input("do you wannna esc,yes to break, others to try again.") == "yes":
#         break
#      else:
#         print("wait a second.")

###练习10.2
# from pathlib import Path
#
# path = Path('learning_python.txt')
# contents = path.read_text()
# lines = contents.splitlines()
#
# new_lines = []
# for line in lines:
#     modifined_lines = line.replace('python', 'c')###replace 只能作用于字符串，要么转为字符串，要么保留行的话对每一个元素都得改
#     new_lines.append(modifined_lines)
# for line in new_lines:
#     print(line)
#
#
#

###写入文件:
# from pathlib import Path
#
# path = Path('programming.txt')
# path.write_text("I love programming!")###write函数只能写入字符串，用前用str()换,好处是自动打开、自动换、自动关，文件不会损坏
# contents = "I love the programming\n"
# contents += "we can enjoy it from the programming\n"
# contents += "we are the presenter\n"
# path.write_text(contents)###下一次write会覆盖上一次
# print("success to write in")

###练习10.5
# from pathlib import Path
# path = Path("name_for_write.txt")
# content=''
# n=0
# name=''
# while True:
#     name = input("input your name to write in the name book or input 'out' to esc ,your name will be write in it")
#     if name != "out":
#        content += f"{name}\n"
#        n += 1
#        print(f"name write time:{n}")
#     else:
#        break
# path.write_text(content)
# print("your name are already writen in")

###异常:
# n=input("input the fomula( only:+-*/）,python will be coculate" )
# try:
#   print(eval(n))
# except ZeroDivisionError:###利用除零错误建立的结果函数，用来报错
#   print("you can't coculate it")

###异常避免崩溃,else代码块:
# print("Give my two number,I'll divide them")
# print("Enter q or esc to quit in any time.")
#
# while True:
#     first_num=input("first number?")
#     if first_num == "q" or first_num == "esc":
#         break
#     second_num = input("second number?")
#     if second_num == "q" or second_num == "esc":
#         break
#     try:
#         answer= int(first_num)/int(second_num)
#     except ZeroDivisionError:
#         print("You can't divide 0")
#     else:
#         print(answer)
# print("finish the code")
###处理FileNotFoundError:
# from pathlib import Path
#
# path = Path('aline.txt')
# content=""
# try:
#     content = path.read_text()
#     print(content)
# except FileNotFoundError:
#     print("Sorry,We can't find the text")
###分析文本:
# from pathlib import Path
# path = Path('alice.txt')###本身path只代表检索对象而非内容
# try:
#     contents = path.read_text(encoding='utf-8')###转为8进码防止乱码文字
# except FileNotFoundError:
#     print("we can't find it")
# else:
#     word = contents.split()
#     num_word=len(word)
#     print(f"The file {path} has about {num_word} word.")
#
###当然可以使用函数来帮助集成tryescept
# from pathlib import Path
#
# def text_word_count(path):
#  try:
#   contents = path.read_text(encoding='utf-8')
#  except FileNotFoundError:
#      print("we can't find it")
#  else:
#      word = contents.split()
#      num_word=len(word)
#      print(f"The file {path} has about {num_word} word.")
#
# path = Path("alice.txt")###路径解析必须要在def函数外面，不能在里面
# text_word_count(path)###指明调用的对象
#

###静默失败:
# from pathlib import Path
# def text_count(path):
#      try:
#        contents = path.read_text(encoding='utf-8')
#      except FileNotFoundError:
#        pass###不再报出提示而是偷偷略过错误，直至结束进程
#      else:
#        word = contents.split()
#        num_word=len(word)
#        print(f"The file {path} has about {num_word} word.")
# while True:
#    n = input("what do you wanna to find,input 'q' to quit")
#    if n !="q":
#     path = Path(f'{n}')
#     text_count(path)
#    else:
#     print("thanks for using")
#     break

###练习10.6:

# c=0
# while True:
#    user_input = input("what do you wanna to plus:input like: 12,22,you can also input the 'q' to quit")
#    if user_input == "q":
#        print("have a nioce day!")
#        break
#    try:
#        x, y = map(float, [s.strip() for s in user_input.split(',')])
#        a = x
#        b = y
#        c = a + b
#        print(c)
#    except ValueError:
#      print("oh...you can only input the number,or use the ',' and double numbers")

###练习10.10:
# from pathlib import Path
# u_input = ''
# while True:
#  try:
#     u_input=input("you can input the text or doc name to  count the word you want "
#            "to find or you can also input the 'esc' to quit all the time")
#     path = Path(u_input)
#     if u_input != 'esc':
#         content = path.read_text(encoding='utf-8')
#         word = input("which word do you wannna to find")
#         num_count=content.lower().count(word)
#         print(num_count)
#     else:
#         print("welcome to used again!")
#         break
#  except FileNotFoundError:
#    print(" I can't find it,please input the another name" )
#

###数据存储:
# from pathlib import Path
# import json
#
# number = [2,3,4,5,5,76,7676]
# path = Path('number.json')
# content = json.dumps(number)
# path.write_text(content)


###保存并读取用户生成的数据:
# from pathlib import Path
# import json
#
# user_name = input("what's your name")
#
# path = Path('user_name.json')
# content = json.dumps(user_name)
# path.write_text(content)
#
# print(f"we'remeber your name and save it")

###引用保存的数据:
# from pathlib import Path
# import json
#
# path= Path('try/user_name.json')###py的文件界的文件，可以加入文件夹名来方便读取，如果是计算机or硬盘内的文件，需要全体路径并用/分开
# content = path.read_text()
# username = json.loads(content)
#
# print(f"welcome back，{username}")

###利用函数重构:
# from pathlib import Path
# import json
#
# def User_name_get(path):
#     if path.exists:
#         try:
#           content = path.read_text()
#           username = json.loads(content)
#           return username
#         except json.decoder.JSONDecodeError:###防止在json里的非法字符停止程序或者输出非法字符错误
#             return None
#     else:
#         return None
#
# def greet_user():
#     path = Path('try/user_name.json')
#     username = User_name_get(path)
#     if username:
#         print(f"welcome back,{username}!")
#     else:
#         username = input("please input your name")
#         content = json.dumps(username)
#         path.write_text(content)
#         print(f"we will hang on your name on the privite namebookm,{username}")
#
# greet_user()

###练习10.13 & 10.14:
from pathlib import Path
import json

def user_name_get(path):
    if path.exists():
       path = Path('try/user_name.json')
       content = path.read_text()
       try:
          username = json.loads(content)
          return username
       except json.decoder.JSONDecodeError:
          return None
    else:
         return None

def user_name_ask(path):
    username = input("what is your user name")
    content = json.dumps(username)
    path.write_text(content)
    print(f"your name has been remembered,{username}")

def user_name_ensure(username,path):
    choice=input(f"Is it your name?{username},input,'no' to input a new ,other words to continue")
    if choice == "no":
        user_name_ask(path)
    else:
        pass

def greet_username():
    path = Path('try/user_name.json')
    username = user_name_get(path)
    if username:
        user_name_ensure(username, path)
        username = user_name_get(path)
        input(f"welcome back,{username}!")
    else:
        user_name_ask(path)
        print("you can try again")

greet_username()