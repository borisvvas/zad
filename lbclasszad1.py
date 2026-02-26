# дефинирайте класа person, с атрибути name, surname , age, nationality, конструктор който да инициализира полетата, метод принт инфо който отпечатва имената и националноста на съответното лице. Създайте 3 обекта от класа, вика се принт инфо.
class Person:
    def __init__(self, name, surname, age, nationality):
        self.name = name
        self.surname = surname
        self.age = age
        self.nationality = nationality

    def PrintInfo(self):
        print(f"{self.name} {self.surname}, {self.nationality}")



person1 = Person("Ivan", "Petrov", 30, "Bulgarian")
person2 = Person("Maria", "Georgieva", 25, "Bulgarian")
person3 = Person("John", "Smith", 35, "American")

# person1.PrintInfo()
# person2.PrintInfo()
# person3.PrintInfo()

# клас студент който наследява Person, има два нови атрибута университет и гоидна на обучение, предефинирайте за него метода принт инфо, таке, че да принтира и новите полета, създайте 3 обекта на class Student и извикайте принт инфо
class Student(Person):
    def __init__(self, name, surname, age, nationality, university, year):
        Person.__init__(self, name, surname, age, nationality)
        self.university = university
        self.year = year
    
    def PrintInfo(self):
        print(f"{self.name}, {self.surname}, {self.nationality}, {self.university}, {self.year}")

student1 = Student("Petar", "Ivanov", 20, "Bulgarian", "Sofia University", 2)
student2 = Student("Anna", "Koleva", 22, "Bulgarian", "Plovdiv University", 3)
student3 = Student("Michael", "Brown", 21, "American", "Harvard University", 1)

# student1.PrintInfo()
# student2.PrintInfo()
# student3.PrintInfo()

# клас Lector, който наследява Person, два нови атрибута университет и стаж, променяме принт инфо, създаваме 2 обекта на Lector и извикваме принт инфо
class Lector(Person):
    def __init__(self, name, surname, age, nationality, university, experience):
        Person.__init__(self, name, surname, age, nationality)
        self.university = university
        self.experience = experience
    def PrintInfo(self):
        print(f"{self.name}, {self.surname}, {self.age}, {self.nationality}, {self.university}, {self.experience}")

lector1 = Lector("Daniela", "Goceva", 40, "Bulgarian", "Sofia University", 15)
lector2 = Lector("Boris", "Vasilev", 18, "Bulgarian", "Sofia University", 1)

# lector1.PrintInfo()
# lector2.PrintInfo()

# добавяме в класа Lector  речник в който ключ е факултетен номер на студент, а стойност е оцена на студент, в клас студент добавяме ново поле факултетен номер, в класа Lector,  добавяме нов метод който добавя студент с ключ, факлутетен номер и стойност 0. Метод в клас Lector, който по факлултетен номер поставя оценка на съответният студент. Предефинирайте за Lector принт инфо, да принтира и студентите с техните оценки, към класа на лектора се добавя метод average grade.
class Lector(Person):
    def __init__(self, name, surname, age, nationality, university, experience):
        Person.__init__(self, name, surname, age, nationality)
        self.university = university
        self.experience = experience
        self.students_grades = {}

    def add_student(self, faculty_number):
        self.students_grades[faculty_number] = 0
        
    def set_grade(self, faculty_number, grade):
        if faculty_number in self.students_grades:
            self.students_grades[faculty_number] = grade
    
    def average_grade(self):
        if len(self.students_grades) == 0:
            return 0
        return sum(self.students_grades.values()) / len(self.students_grades)
    
    def PrintInfo(self):
        print(f"{self.name}, {self.surname}, {self.age}, {self.nationality}, {self.university}, {self.experience}")
        for faculty_number, grade in self.students_grades.items():
            print(f"Student Faculty Number: {faculty_number}, Grade: {grade}")

lector1 = Lector("Daniela", "Goceva", 40, "Bulgarian", "Sofia University", 15)
lector1.add_student("FN123")
lector1.set_grade("FN123", 5)
lector1.add_student("FN456")
lector1.set_grade("FN456", 6)

lector1.PrintInfo()
print(f"Average Grade: {lector1.average_grade()}")

        
    
