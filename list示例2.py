num_list1 = [19, 23, 54, 64, 875, 20, 109, 232, 123, 54]
num_list2 = [55, 80, 72, 35, 60, 123, 54, 29, 91]
# num_list_sum = num_list1 + num_list2
# num_list_sum.sort()
# # i = 0
# # while i < len(num_list_sum) - 1:
# #     if num_list_sum[i] == num_list_sum[i + 1]:
# #         num_list_sum.pop(i)
# #         continue
# #     else:
# #         i += 1
# print('去重后的列表:',num_list_sum)
# # 第一种去重方法，自己写的

for num in num_list1:
    if num not in num_list2:
        num_list2.append(num)
num_list2.sort()
print("去重后的列表:", num_list2)
# 第二种去重方法，更加简便
