# # 元组的基本操作 - tuple ---  元素不支持修改
# # 定义
# t1 = (81, 12, 23, 56, 77, 88, 231, 12)
# print(t1)
# print(type(t1))

# # 索引访问
# print(t1[1])

# # 切片
# print(t1[:4])

# # count() 统计元素的个数

# print(t1.count(12))


# # index() 获取元素的索引(多个元素则获取第一个元素的索引)

# print(t1.index(12))


# # 注意点:如果定义单元素的元组,单个元素之后需要加上,
# t2 = ()
# print(t2)
# print(type(t2))

# t3 = (100,)
# print(t3)
# print(type(t3))

# # 组包操作
# t4 = t1 + t3
# print(t4)

# # 解包操作
# t5 = (22, "abc", 44, 55)
# # 基础解包:变量数量与元组长度相同
# a, b, c, d = t5
# print(a)
# print(b, c, d)

# # 扩展解包,(*收集剩余的元素封装到列表当中)
# *x, y = t5
# print(x, y)
# print(type(x))
# *other, last2, last1 = t5
# print(other)
# print(last2)
# print(last1)

# 案例1:现有两个变量，分别为:a=10，b=20，现需要将这两个变量值交换，然后输出到控制台。
# a=10
# b=20
# a,b=b,a
# print(a)
# print(b)


# 根据如下提供的学生成绩单，完成如下需求：
# 1. 计算每个学生的总分、各科平均分，然后一并输出出来。


students = (
    ("S001", "王林", 85, 92, 78),
    ("S002", "李慕婉", 92, 88, 95),
    ("S003", "十三", 78, 85, 82),
    ("S004", "曾牛", 88, 79, 91),
    ("S005", "周轶", 95, 96, 89),
    ("S006", "王卓", 76, 82, 77),
    ("S007", "红蝶", 89, 91, 94),
    ("S008", "徐立国", 75, 69, 82),
    ("S009", "许木", 86, 89, 98),
    ("S010", "遁天", 66, 59, 72),
)
print("学号\t\t姓名\t\t语文\t\t数学\t\t英语\t\t总分\t\t平均分")
# print("优秀学生如下")
# for s in students:
#     total = s[2] + s[3] + s[4]
#     avg = total / 3
#     #   print(f"{s[0]}\t\t{s[1]}\t\t{s[2]}\t\t{s[3]}\t\t{s[4]}\t\t{total}\t\t{avg:.1f}")

#     if avg > 90:
#         print(s[0], s[1])


for id, name, chinese, math, english in students:  # 元组解包操作
    total = chinese + math + english
    avg = total / 3
    print(f"{id}\t\t{name}\t\t{chinese}\t\t{math}\t\t{english}\t\t{total}\t\t{avg:.1f}")

# 2. 统计各科成绩的最低分、最高分、平均分，并输出。
# 方法1
# min1 = 100

# for s1 in students:
#     min1 = min(min1, s1[2])
# print("语文最低分：", min1)
# min1 = 100

# for s1 in students:
#     min1 = min(min1, s1[3])
# print("数学最低分：", min1)

# min1 = 100
# for s1 in students:
#     min1 = min(min1, s1[4])
# print("英语最低分：", min1)


# 3. 查找成绩优秀（平均分大于 90）的学生，并输出。
