#if的条件测试
#user_input=input("what should I do now?")
import tkinter as tk
from tkinter import messagebox
#选择后的回调函数
def select_option(letter,option):
    messagebox.showinfo("your choice",f"you click the {letter},the ending you will be is:{option}")
#创建主窗口
root=tk.Tk()
root.title("the choices")
root.geometry("400x200")#设置窗口大小
option = {
     "A":"kill the stranger",
     "B":"save the stranger",
     "C":"ran away",
     "D":"look on with folded arms"
      }
#创建循环字按钮
for idx,(letter,content) in enumerate(option.items()):

#创建按钮，调用select函数
     btn=tk.Button(
        root,
        text=f"{letter}-{content}",#字母+选项形式
        command=lambda l=letter,c=content:select_option(l,c),
        width=30,
        height=2
     )
     btn.pack(pady=5)
root.mainloop()
