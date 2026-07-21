class Person:
    def name(self):
        print("Person: Dilip")

class Student(Person):
    def study(self):
        print("Dilip studies Computer Engineering.")

class Player(Person):
    def play(self):
        print("Dilip plays football.")

s = Student()
s.name()
s.study()

p = Player()
p.name()
p.play()