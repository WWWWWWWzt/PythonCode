# # 字典dict--->Key不能重复(如果重复,后面的值会覆盖前面的值),key必须得是不可变类型(str,int,float,tuple)
# # 定义字典
# dict1 = {"王林": 670, "李慕晚": 608, "徐立国": 580, "韩立": 688}
# print(dict1["王林"])
# print(type(dict1))

# print(dict1.values())


# 通过控制台菜单与用户交互。具体功能如下:
# 开发一个购物车管理系统，实现商品信息的添加、修改、删除、查询功能。系统使用字典结构存储商品数据，
# 1.添加购物车:用户根据提示录入商品名称、以及该商品的价格、数量，保存该商品信息到购物车。
# 2.修改购物车:要求用户输入要修改的购物车商品名称，然后再提示输入该商品的价格、数量，输入完成后修改该商品信息。
# 3.删除购物车:要求用户输入要删除的购物车名称，根据名称删除购物车中的商品。
# 4.查询购物车:将购物车中的商品信息展示出来，格式为:"商品名称:xxx，商品价格:xxx，商品数量:xxx"。
# 5.退出购物车


print("欢迎使用购物车!")
print("# # # # # 购物车系统 # # # # #")
print("#       1.添加购物车         #")
print("#       2.修改购物车         #")
print("#       3.删除购物车         #")
print("#       4.查询购物车         #")
print("#       5.退出购物车         #")
print("# # # # # # # # # # # # # #  #")
dict1 = {}
while True:
    choice1 = int(input("请输入您要执行的操作:"))
    match choice1:
        case 1:
            get_list = input("请输入您要添加的商品名称,价格,数量:").split(",")
            dict1[get_list[0]] = get_list[1:]
        case 2:
            get_name = str(input("请输入您需要修改的商品名称:"))
            get_price = float(input("请输入您需要修改的商品价格:"))
            get_num = int(input("请输入您需要修改的商品数量:"))
            dict1[get_name][0] = get_price
            dict1[get_name][1] = get_num
        case 3:
            get_name = str(input("请输入您需要删除的商品名称:"))
            if get_name in dict1:
                del dict1[get_name]
            else:
                print("商品不存在！")
        case 4:
            for i in dict1:
                print("商品名称是:", i, "价格为:", dict1[i][0], "数量为:", dict1[i][1])
        case 5:
            break
