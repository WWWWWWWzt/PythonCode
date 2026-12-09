# # 类
# # 定义类---->不推荐动态的为对象添加属性
# class Student:
#     pass


# # 创建对象
# wzt1 = Student()
# # 动态的为对象添加属性
# wzt1.name = "王郑涛"
# wzt1.number = "2023082108"
# wzt1.age = 21
# print(wzt1.__dict__)  # 将对象中所有的属性以字典形式输出


# class Car:
#     # __init__方法是初始化的方法，会在对象创建时自动调用，可以在该方法中为对象设置对应的属性;
#     # self:是第一个参数，表示当前所创建出来的实例对象
#     def __init__(self, c_brand, c_name, c_price):
#         self.brand = c_brand
#         self.name = c_name
#         self.price = c_price
#         print("Car类型的对象初始化完毕")


# C1 = Car("BMW", "X5", "500000")
# print(C1.__dict__)


class Car:
    # 类属性----->所有实例对象共享
    wheel = 4
    tax_rate = 0.1

    # __init__方法是初始化的方法，会在对象创建时自动调用，可以在该方法中为对象设置对应的属性;
    # self:是第一个参数，表示当前所创建出来的实例对象
    def __init__(self, c_brand, c_name, c_price: float):
        self.brand = c_brand
        self.name = c_name
        self.price = c_price
        self.wheel = 2
        print("Car类型的对象初始化完毕")

    # ------------------------------------------魔法方法------------------------------------------
    def __str__(self) -> str:
        return f"品牌：{self.brand} 车名：{self.name} 价格：{self.price}"

    def __eq__(self, other) -> bool:
        return (
            self.name == other.name
            and self.price == other.price
            and self.brand == other.brand
        )

    def __lt__(self, other):
        return self.price < other.price

    # ------------------------------------------定义实例方法----------------------------------------

    def running_self(self):
        print(f"{self.brand}:{self.name} 正在高速行驶")

    def total_cost(self, discount: float, rate: float):
        return self.price * discount + self.price * rate


c1 = Car("BMW", "X5", 500000)
print(c1.total_cost(0.8, 0.1))
c1.running_self()
c2 = Car("Mecidis", "E300", 450000)
print(c1 == c2)  # 输出为False 默认基于对象的地址进行比较
print(c1 < c2)
print(c2)

print(c1.wheel)  # 通过对象查找属性时会先查找实例属性;实例属性不存在，再查找类属性

# 通过类名访问类属性
print(Car.wheel)
