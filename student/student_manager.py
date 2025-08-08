
import json
import os
import matplotlib.pyplot as plt
from .student import Student

class StudentManager:
    def __init__(self):
        self.students = []

    def add_student(self):
        try:
            student_id = input("Nhập ID: ")
            name = input("Nhập tên: ")
            gpa = float(input("Nhập GPA: "))
            student = Student(student_id, name, gpa)
            self.students.append(student)
            print("✅ Thêm sinh viên thành công.")
        except Exception as e:
            print("❌ Lỗi khi thêm sinh viên:", e)

    def display_all(self):
        if not self.students:
            print("📭 Không có sinh viên nào.")
        for student in self.students:
            print(student)

    def display_good_students(self):
        found = False
        for student in self.students:
            if student.gpa >= 8:
                print(student)
                found = True
        if not found:
            print("📭 Không có sinh viên giỏi (GPA >= 8).")

    def save_to_file(self, filename='data/students.json'):
        try:
            with open(filename, 'w') as f:
                data = [s.to_dict() for s in self.students]
                json.dump(data, f, indent=4)
            print(f"💾 Đã lưu {len(self.students)} sinh viên vào file {filename}")
        except Exception as e:
            print("❌ Lỗi khi lưu file:", e)

    def load_from_file(self, filename='data/students.json'):
        if not os.path.exists(filename):
            return
        try:
            with open(filename, 'r') as f:
                data = json.load(f)
                self.students = [Student.from_dict(s) for s in data]
            print(f"📂 Đã tải {len(self.students)} sinh viên từ file.")
        except Exception as e:
            print("❌ Lỗi khi đọc file:", e)

    def view_by_id(self, student_id):
        for student in self.students:
            if student.student_id == student_id:
                print(student)
                return
        print("❌ Không tìm thấy sinh viên với ID đó.")

    def draw_gpa_chart(self):
        try:
            if not self.students:
                print("📭 Không có dữ liệu để vẽ biểu đồ.")
                return
            names = [s.name for s in self.students]
            gpas = [s.gpa for s in self.students]
            plt.bar(names, gpas, color='skyblue')
            plt.xlabel('Tên sinh viên')
            plt.ylabel('GPA')
            plt.title('Biểu đồ GPA sinh viên')
            plt.xticks(rotation=30)
            plt.tight_layout()
            plt.show()
        except Exception as e:
            print("❌ Lỗi khi vẽ biểu đồ:", e)
