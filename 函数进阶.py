# args[2] = 100


# def circle_area_len(r):
#     global args[2]  # 表示使用的是全局变量的值
#     args[2] = 10000
#     """
#     该函数是用来计算元的面积以及周长（保留一位小数）
#     返回两个值,1为面积2为周长
#     """
#     return r**2 * 3.14, round(2 * 3.14 * r, 1)


# circle_area_len(2)
# print(args[2])


# # 当函数参数不定长时可使用------会封装在元组中(位置传参) *
# def calc_data(*args):
#     return max(args), min(args), round(sum(args) / len(args), 1)

# data = calc_data(10, 20, 30, 40, 40, 50, 60)
# print(data)
# #关键字传参----key和value都会被接收，生成一个字典 **


# def calc_data1(*args, **kwargs):
#     min_data = min(args)
#     max_data = max(args)
#     avg_data = sum(args) / len(args)

#     if kwargs.get("round") != None:
#         avg_data = round(sum(args) / len(args), kwargs["round"])
#     if kwargs.get("print"):
#         print(min_data, max_data, avg_data)
#     return min_data, max_data, avg_data


# calc_data1(123, 4124, 435, 6124, 241, 231, 52, 35, 22, round=2, print=True)
# 加

# def add(x, y):
#     return x + y


# # 减
# def subtract(x, y):
#     return x - y


# # 乘
# def multiply(x, y):
#     return x * y


# # 除
# def divide(x, y):
#     return x / y


# def hanshu(x, y, orep):  # 参数中有函数时，函数的意义是表明处理数据的逻辑
#     return orep(x, y)


# print(hanshu(10, 20, divide))

# # 匿名函数定义

# # lambda 参数列表:函数体

# add = lambda x, y: x + y
# print(add(10, 20))


# 计算n的阶乘
# def jc(n):
#     if n - 1 > 0:
#         return n * jc(n - 1)
#     else:
#         return n


# print(jc(5))

# # 定义一个函数，用于根据传入的一批商品信息(商品名、价格、数量)、优惠(优惠券、积分抵扣),运费信息计算订单的总金额。
# 具体规则如下:
# 优惠券需要商品金额满5000才可以使用，且优惠券金额不能超过商品总价。
# 积分抵扣需要商品总金额满5000才可以使用，100积分抵扣1元(且抵扣金额不能超过商品总价，积分只能整百抵扣)。


def total_price(*args, discount, jifen, yunfei):
    total_price = [i[1] * i[2] for i in args]
    total = sum(total_price)
    final_price = total + yunfei
    if total > 5000 and discount < total:
        final_price -= discount
    if total > 5000 and jifen < total * 100:
        final_price -= jifen // 100
    return final_price


print(
    total_price(
        ["5090", 10000, 8],
        ["iphone duo", 20000, 5],
        discount=4000,
        jifen=201231,
        yunfei=300,
    )
)
