class Person:
    def introduction(self):
        print("I am Dilip.")

class Engineer(Person):
    def introduction(self):
        print("I am Dilip, a Computer Engineering student.")

e = Engineer()
e.introduction()