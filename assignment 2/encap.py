class Student:
    def __init__(self):
        self.__name = "Dilip"

    def display(self):
        print("Student Name:", self.__name)

s = Student()
s.display()