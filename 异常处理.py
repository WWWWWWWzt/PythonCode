# try:
#     print("==================================")
#     # print(myname)
#     # print("ABC"[10])
#     print("==================================")

# except NameError as e:  # 捕获到nameerror类型的错误
#     print("程序出错了，请联系管理员:异常信息:", e)
# except Exception as e:  #  捕获所有异常
#     print("程序出错了，请联系管理员:异常信息:", e)
# finally:
#     print("资源释放!")



    # 异常的传递
def fun1():
    print("fun1 ... running ...")
    fun2()


def fun2():
    print("fun2 ... running ...")
    fun3()


def fun3():
    print("fun3 ... running ...")
    print(my_color)

try:
    if __name__ == '__main__':
        fun1()