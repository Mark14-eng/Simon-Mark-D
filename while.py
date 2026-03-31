
#while语句：
i=1;s=0;t=0;Q=0
while True:
       input_str=input("what number you wanna caculate?(you can only input the num):")#输入的都是字符串，必须手动改为数字格式！
       try:
          Q=float(input_str)
          break #退出验证
       except ValueError:
           print("NUM ONLY!")

import time
while i<=Q: 
    s+=i
    i+=1
    while i<=Q and t<=i:
        time.sleep(0.1)
        print(f"正在执行运算，过程量{t}")
        t+=1
print(f"计算结果是{s},计算了{t}次")
#while语句小练习之99乘法表
i=1
import time
while i<=9:
    j=1
    while j<=i:#输出表格且不换行
        print(f"{j}*{i}={i*j}",end="\t")
        j+=1
    print( )#自动换行
    time.sleep(1)
    i+=1


