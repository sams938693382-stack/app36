class Student:
    def __init__(self, name, age, grade):
        self.name = name
        self.age = age
        self.grade = grade
        self.points = 0

    def info(self):
        print(self.name)
        print(self.age)
        print(self.grade)

    def add_point(self, point):
        self.points += point
        print(self.points)

    def study(self):
        print(self.name, "dars qilyapti")

    def exam(self):
        print("Imtihon topshirdi")

    def sleep(self):
        print("Uxlayapti")

    def eat(self):
        print("Ovqatlanyapti")

    def play(self):
        print("Oyin oynayapti")

    def walk(self):
        print("Sayr qilyapti")

    def reset(self):
        self.points = 0
        print("Ball nol boldi")


s1 = Student("Ali", 16, 10)

s1.info()
s1.add_point(5)
s1.study()
s1.exam()
s1.sleep()
s1.eat()
s1.play()
s1.walk()
s1.reset()