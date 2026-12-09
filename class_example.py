# 采用面向对象的编程思想，完成教务管理系统的开发。教务管理系统可以管理在校学生的成绩信息，通过控制台菜单与用户交互，具体的功能如下：

# 1. 添加学生成绩： 根据输入的学生姓名、语文成绩、数学成绩、英语成绩，记录在系统中。

# 1.1 输入学生姓名、语文成绩、数学成绩、英语成绩

# 1.2 检查学生姓名是否已存在，如果学生不存在，再添加（存在则，不添加）

# 1.3 验证成绩范围（0-100分）

# 1.4 创建学生对象并添加到系统

# 2. 修改学生成绩： 根据输入的学生姓名，修改对应的学生成绩。

# 2.1 输入要修改的学生姓名

# 2.2 根据姓名查找该学生，显示该学生当前成绩信息

# 2.3 输入新的语文、数学、英语成绩

# 2.4 更新学生成绩数据

# 3. 删除学生成绩： 根据输入的学生姓名，删除对应的学生成绩。

# 4. 查询指定学生成绩： 根据输入的学生姓名，查找对应的学生成绩，并输出。

# 4.1 输出格式为：
# 姓名：张三 | 语文：85 | 数学：90 | 英语：88 | 总分：263


# 5. 展示全部学生成绩： 展示出系统中所有学生的成绩。
class EduManagement:
    system_version = "1.0.0"
    system_name = "教务管理系统"

    def __init__(self, s_student) -> None:
        self.student_list = s_student

    def add(self):
        name = input("请输入学生姓名:")
        for s in self.student_list:
            if s.name == name:
                print("学生姓名已存在于系统中,无法添加！")
                return
        chinese = int(input("请输入学生语文成绩:"))
        math = int(input("请输入学生数学成绩:"))
        english = int(input("请输入学生英语成绩:"))
        if 0 <= chinese <= 100 and 0 <= math <= 100 and 0 <= english <= 100:
            student1 = Student(name, chinese, math, english)
            self.student_list.append(student1)
            print("学生信息添加成功！")
            return
        else:
            print("各科成绩需在0-100之间!")
            return

    def change(self):
        name = input("请输入需要修改的学生姓名:")
        a = False
        for s in self.student_list:
            if s.name == name:
                a = True
                print(
                    f"姓名：{s.name} | 语文：{s.chinese} | 数学：{s.math} | 英语：{s.english}| 总分：{s.chinese + s.math + s.english}"
                )
                chinese = int(input("请输入学生新的语文成绩:"))
                math = int(input("请输入学生新的数学成绩:"))
                english = int(input("请输入学生新的英语成绩:"))
                if 0 <= chinese <= 100 and 0 <= math <= 100 and 0 <= english <= 100:
                    s.chinese = chinese
                    s.math = math
                    s.english = english
                    print(s)
                else:
                    print("各科成绩需在0-100之间!")
                return
        if not a:
            print("未查找到该学生!")
            return

    def delete(self):
        name = input("请输入需要删除的学生姓名:")
        a = False
        for s in self.student_list:
            if s.name == name:
                self.student_list.remove(s)
                print("删除成功！")
                return
        if not a:
            print("未查找到该学生!")
            return

    def search(self):
        name = input("请输入需要查询的学生姓名:")
        a = False
        for s in self.student_list:
            if s.name == name:
                print(s)
                return
        if not a:
            print("未查找到该学生!")
            return

    def shuchu(self):
        if not self.student_list:
            print("当前系统没有学生信息！")
            return
        for s in self.student_list:
            print(s)


class Student:
    def __init__(self, s_name, s_chinese, s_math, s_english) -> None:
        self.name = s_name
        self.chinese = s_chinese
        self.math = s_math
        self.english = s_english

    def __str__(self) -> str:
        return f"姓名：{self.name} | 语文：{self.chinese} | 数学：{self.math} | 英语：{self.english}| 总分：{self.chinese + self.math + self.english}| 平均分:{round((self.chinese + self.math + self.english) / 3, 2)}"

    # # 修改学生的成绩
    # def update_score(self, chinese=None, math=None, english=None):
    #     if chinese is not None:
    #         self.chinese = chinese
    #     if math is not None:
    #         self.math = math
    #     if english is not None:
    #         self.english = english


system = EduManagement([])
print("欢迎使用教务系统!")
print("# # # # # # 教务系统 # # # # # #")
print("#       1.添加学生成绩         #")
print("#       2.修改学生成绩         #")
print("#       3.删除学生成绩         #")
print("#       4.查询学生成绩         #")
print("#     5.展示全部学生成绩       #")
print("#       6.退出教务系统         #")
print("# # # # # # # # # # # # # # # #")
while True:
    order = int(input("请输入需要执行的操作:"))
    try:
        match order:
            case 1:
                system.add()
            case 2:
                system.change()
            case 3:
                system.delete()
            case 4:
                system.search()
            case 5:
                system.shuchu()
            case 6:
                break
    except Exception as e:
        print("程序出错了，请联系管理员:异常信息:", e)
