# 导入模块 ---->调用方式:模块名.功能名 别名.功能名
# import random
# a = random.randint(1, 100)
# import random as rd

# a = rd.randint(1, 100)

# 2.导入模块中的功能 from ... import ....  ---->调用方式: 功能名/别名
# from random import randint as rdint
from random import *  # 通配符

a = randint(100, 1000)
print(a)
