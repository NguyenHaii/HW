# main.py
from student.student_manager import StudentManager

def main():
    manager = StudentManager()
    manager.load_from_file()

    while True:
        print("\n====== MENU ======")
        print("1. Thêm sinh viên")
        print("2. Hiển thị tất cả sinh viên")
        print("3. Hiển thị sinh viên giỏi GPA >= 8")
        print("4. Lưu ra file")
        print("5. Xem thông tin sinh viên theo ID")
        print("6. Vẽ biểu đồ GPA")
        print("7. Thoát chương trình")

        choice = input("Chọn chức năng: ")

        if choice == "1":
            manager.add_student()
        elif choice == "2":
            manager.display_all()
        elif choice == "3":
            manager.display_good_students()
        elif choice == "4":
            manager.save_to_file()
        elif choice == "5":
            student_id = input("Nhập ID cần tìm: ")
            manager.view_by_id(student_id)
        elif choice == "6":
            manager.draw_gpa_chart()
        elif choice == "7":
            print("👋 Thoát chương trình.")
            break
        else:
            print("❌ Lựa chọn không hợp lệ!")

if __name__ == "__main__":
    main()
