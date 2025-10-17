#—————PERSON
class Person:
    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age

    def __str__(self):
        return f"{self.name}, {self.age} years old"

#—————TEACEHR
class Teacher(Person):
    def __init__(self, name: str, age: int, subject: str):
        super().__init__(name, age)
        self.subject = subject

    def __str__(self):
        return f"Teacher: {super().__str__()}, Subject: {self.subject}"

#—————STUDENT
class Student(Person):
    def __init__(self, name: str, age: int, grade: int):
        super().__init__(name, age)
        self.grade = grade

    def __str__(self):
        return f"Student: {super().__str__()}, Grade: {self.grade}"

#—————SCHOOL
class SchoolClass:
    def __init__(self, class_name: str):
        self.class_name = class_name
        self.members = []  

    def add_member(self, person: Person):
        self.members.append(person)

    def list_members(self):
        print(f"Class {self.class_name} Members:")
        for member in self.members:
            print(f" - {member}")

#—————USAGE
if __name__ == "__main__":
    class_1a = SchoolClass("1A")

    teacher = Teacher("Ms. Smith", 35, "Math")
    student1 = Student("Alice", 14, 9)
    student2 = Student("Bob", 15, 9)

    class_1a.add_member(teacher)
    class_1a.add_member(student1)
    class_1a.add_member(student2)

    class_1a.list_members()
    print(teacher)
