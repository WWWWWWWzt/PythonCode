# 字符串 基本操作 字符串不可变，无法修改
# s = "Hello,Python"
# print(s[4])
# print(s[-8])

# # for i in s:
# #     print(i)

# # 切片
# print(s[:5])
# print(s[-1:-7:-1])

# # 步长
# print(s[::2])


# --------------------------字符串常用方法---------------------------------

# s = "Hello-Python-Hello-World"
# # find()查找指定字符串第一次出现的索引位置
# index = s.find("-")
# print(index)

# # count()统计子字符串在指定字符串中出现的次数
# c = s.count("o")
# print(c)

# # upper()转为大写
# su = s.upper()
# print(su)

# # lower()转为小写
# sl = s.lower()
# print(sl)

# # split()将字符串按照指定字符串切割- 列表
# slist = s.split("-")
# print(slist)

# # strip()去除字符串两端的空格
# ss = s.strip()

# # replace()将字符串中的指定子串替换为新的内容 sr: 'Hello_Python_Hello_World'
# sr = s.replace("-", "_")
# print(sr)

# # startswith()/endswith()判断字符串是否是以指定的字符串开头/结尾，返回布尔值
# print(s.startswith("Hello"))
# print(s.endswith("Python"))


# ----------------------------------------------------字符串案例------------------------------------
# 案例1:邮箱格式验证:用户输入一个邮箱，验证邮箱格式是否正畸(包含一个司和至少一个.)，如果输入正确，输出”邮箱格式正确”，否则输出”邮箱格式错误”
# 方式1
# mail = str(input("请输入您的邮箱:"))

# if mail.count("@") == 1 and mail.count(".") >= 1:
#     print("邮箱格式正确")
# else:
#     print("邮箱格式错误")

# 方式2: in 运算符 --->判断字串是否存在字符串中 存在返回True 不存在返回False
# mail = str(input("请输入您的邮箱:"))

# if mail.count("@") == 1 and "." in mail:
#     print("邮箱格式正确")
# else:
#     print("邮箱格式错误")

# 练习1.输入一个字符串，判断该字符串是否是回文(两边对称)
# str1 = input("请输入一个字符串:")
# judge = True

# for i in range(len(str1)):
#     if str1[i] != str1[len(str1) - i - 1]:
#         print("该字符串不是回文字符串!")
#         judge = False
#         break
# if judge:
#     print("该字符串是回文字符串!")

# 练习2.将用户输入的10个字符串，反转后全部转换为大写，然后记录在列表中，最后将列表内容，遍历输出出来。
list = []
for i in range(1, 11):
    str2 = input("请输入字符串!")
    middle_str = str2[-1::-1]
    last_str = middle_str.upper()
    list.append(last_str)
for str_list in list:
    print(str_list)
