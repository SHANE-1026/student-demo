def main():
    manager = StudentManager()
    while True:
        print("\n==== 学生管理系统 ====")
        print("1. 添加学生")
        print("2. 查看学生")
        print("3. 按学号查询学生")
        print("4. 按学号删除学生")
        print("5. 按学号修改成绩")
        print("6. 退出系统")
        choice = input("请输入功能序号：").strip()
        if choice == "1":
            sid = input("输入学号：")
            name = input("请输入姓名：")
            try:
                age = int(input("请输入年龄："))
                score = float(input("请输入成绩："))
            except ValueError:
                print("年龄或成绩输入错误！")
                continue
            stu = Student(sid, name, age, score)
            manager.add_student(stu)
        elif choice == "2":
            manager.show_all()
        elif choice == "3":
            sid = input("请输入要查询的学号：")
            manager.find_by_sid(sid)
        elif choice == "4":
            sid = input("请输入要删除的学号：")
            manager.del_by_sid(sid)
        elif choice == "5":
            sid = input("请输入要修改的学号：")
            try:
                new_score = float(input("请输入新成绩："))
            except ValueError:
                print("成绩必须是数字")
            manager.update_score(sid, new_score)
        elif choice == "6":
            print("退出系统")
            break
        else:
            print("输入错误，请重新输入1-6之间的数字！")
if __name__ == "__main__":
    main()
