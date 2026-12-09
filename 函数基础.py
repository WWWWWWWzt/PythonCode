# 函数定义
# def out_line():
#     print("---------")
#     return True


# 函数调用
# out_line()


# # 注意事项:多个返回值会封装到元组之中
# def circle_area_len(r):
#     """
#     该函数是用来计算元的面积以及周长（保留一位小数）
#     返回两个值,1为面积2为周长
#     """
#     return r**2 * 3.14, round(2 * 3.14 * r, 1)


# # help(circle_area_len)

# print(circle_area_len(10))
# area, len = circle_area_len(10)  # 解包操作
# print(area, len)


# 案例1 计算三角形的面积，输入为底和高
def triangle_area(di, high):
    return round(0.5 * di * high, 2)


print(triangle_area(2, 2))
yuanyin = ("a", "e", "i", "o", "u", "A", "E", "I", "O", "U")


# 案例2 计算输入字符串中的元音字母个数
def num_yuanyinzimu(str1):
    a = 0
    for s in str1:
        if s in yuanyin:
            a += 1
    return a


str2 = input("请输入一个字符串:")
print(num_yuanyinzimu(str2))


# 案例3.定义一个函数:计算传入的班级学员高考成绩列表中成绩的最高分、最低分、平均分(保留1位小数)，并返回。
def students_score(score_list):
    return max(score_list), min(score_list), round(sum(score_list) / len(score_list), 1)


s_list = [600, 405, 506, 595, 589]
print(students_score(s_list))
