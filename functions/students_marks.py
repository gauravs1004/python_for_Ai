class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    @staticmethod
    def hello():
        print("Hello")

    def average_mark(self):
        sum = 0;
        for val in self.marks:
          sum += val
        print("hi", self.name, "your average mark is", sum/3)

s1 = Student("Gaurav", [90, 80, 85])
s1.average_mark()
s1.name = "Saanvi"
s1.average_mark()

Student.hello()
    

