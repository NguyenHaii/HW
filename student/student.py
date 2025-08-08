
class Student:
    def __init__(self, student_id, name, gpa):
        self.student_id = student_id
        self.name = name
        self.gpa = gpa

    def to_dict(self):
        return {
            "id": self.student_id,
            "name": self.name,
            "gpa": self.gpa
        }

    @staticmethod
    def from_dict(data):
        return Student(data["id"], data["name"], data["gpa"])

    def __str__(self):
        return f"ID: {self.student_id}, Name: {self.name}, GPA: {self.gpa}"
