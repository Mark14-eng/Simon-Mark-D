players = ['A', 'B', 'C', 'D']
print(players[0:3])
# exercise
The_list = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i']
print("the first three items in the list are")
print(The_list[0:3])
print("three items in the middle of the list are")


def get_middle_three(The_list):
    n = len(The_list)
    if n < 3:
        return "you need a longer list"
    else:
        start = (n - 3) // 2
        return The_list[start:start + 3]
print(get_middle_three(The_list))
#import the critical model
import math
the_ture = (f"result={math.log(10)}", 2 + 3)
print(the_ture[0:1])

print("おはよう")
#检测语言模块
def detect_language_by_char(text):
    zh_count=en_count=jp_count=0
#遍历字符统计数目：
    for char in text:
        if'\u4e00'<=char<='\u9fff':
            zh_count+=1
        elif'\u0041'<=char<='\u005a'or'\u0061':
            en_count+=1
        elif'\u3040'<=char<='\u30ff':
            jp_count += 1
#计算有效字符数目
    total=zh_count+en_count+jp_count
    if total==0:
         return "null"
    max_count=max(zh_count,en_count,jp_count)
    if max_count==zh_count:
         return "中文"
    elif max_count==en_count:
         return "English"
    elif max_count==jp_count:
         return "日本語"
user_input=input("お名前は何ですか？")
result = detect_language_by_char(user_input)
if result=="null":
       print("何を言っているのか分かりません?")
elif result=="中文":
       print(f"你好,{user_input}")
elif result=="English":
       print(f"hello,{user_input}")
elif result=="日本語":
       print(f"こんにちは、{user_input}")





