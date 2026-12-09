# 1.生成1-20的平方列表。
# 方式1
list1 = []
for i in range(1, 21):
    list1.append(i**2)
print("1-20的平方列表如下", list1)

# 方式二:列表推导式--->就是按照一定的规则快速生成一个列表的方法--> 语法格式1 [要插入的值,for i in range()]
list2 = [i**2 for i in range(1, 21)]
print(list2)


# 2.从如下数字列表中提取所有偶数，并计算其平方，组成一个新的列表。
# 方式1
# num_new = []
# num_list = [19, 23, 54, 64, 87, 20, 109, 232, 123, 43, 26, 55, 72]
# for num in num_list:
#     if num % 2 == 0:
#         num_new.append(num**2)
# print("新的列表为", num_new)

# 方式二:列表推导式--->就是按照一定的规则快速生成一个列表的方法--> 语法格式2 [要插入的值,for i in range() if 条件]
num_list = [19, 23, 54, 64, 87, 20, 109, 232, 123, 43, 26, 55, 72, 63, 24, 62]
num_new = [num**2 for num in num_list if num % 2 == 0]
print("新的列表为", num_new)
