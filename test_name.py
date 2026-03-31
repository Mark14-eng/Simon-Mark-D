# from test import get_formatted_name ###非内置调用报错就报错吧
#
# print("you can input 'q' to quit at any time")
# while True:
#     first = input("please input your first name")
#     if first == 'q':
#         break
#     last = input("please nput your last name")
#     if last == 'q':
#         break
#     formatte_name = get_formatted_name(first,last)
#     print(f"hello,{formatte_name}")
#

###测试开始！
from test import get_formatted_name

def test_first_last_name():
    formatte_name = get_formatte_name('mark','dark')
    assert formatte_name == 'mark dark'