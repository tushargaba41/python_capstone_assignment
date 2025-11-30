
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def display_person(self):
        print(" Person Details ")
        print("Name :", self.name)
        print("Age  :", self.age)


class Student(Person):
    def __init__(self, name, age, course):
        super().__init__(name, age)   
        self.course = course

    def display_student(self):
        print("Course:", self.course)


class Exam(Student):
    def __init__(self, name, age, course, m1, m2, m3):
        super().__init__(name, age, course) 
        self.m1 = m1
        self.m2 = m2
        self.m3 = m3
    
    def compute_total(self):
        return self.m1 + self.m2 + self.m3

    def display_exam(self):
        print("----- Marks -----")
        print("Subject 1:", self.m1)
        print("Subject 2:", self.m2)
        print("Subject 3:", self.m3)
        print("Total Marks:", self.compute_total())


obj = Exam("Tushar Gaba", 18, "BCA", 85, 90, 88)

obj.display_person()
obj.display_student()
obj.display_exam()
