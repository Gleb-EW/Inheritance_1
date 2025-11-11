class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def rate_lecture(self, lecturer, course, grade):
        if not isinstance(lecturer, Lecturer):
            return 'Ошибка'
        if course not in self.courses_in_progress or course not in lecturer.courses_attached:
            return 'Ошибка'
        if course in lecturer.grades:
            lecturer.grades[course] += [grade]
        else:
            lecturer.grades[course] = [grade]


class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []
        self.grades = {}  # теперь есть у всех наследников


class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)


class Reviewer(Mentor):
    def rate_hw(self, student, course, grade):
        if not isinstance(student, Student):
            return 'Ошибка'
        if course not in self.courses_attached or course not in student.courses_in_progress:
            return 'Ошибка'
        if course in student.grades:
            student.grades[course] += [grade]
        else:
            student.grades[course] = [grade]


student1 = Student('Алёхина', 'Ольга', 'Ж')
lecturer1 = Lecturer('Иван', 'Иванов')
reviewer1 = Reviewer('Пётр', 'Петров')

student1.courses_in_progress += ['Python', 'Java']
lecturer1.courses_attached += ['Python', 'C++']
reviewer1.courses_attached += ['Python', 'C++']

print(student1.rate_lecture(lecturer1, 'Python', 7))
print(student1.rate_lecture(lecturer1, 'Java', 8))
print(student1.rate_lecture(lecturer1, 'C++', 8))
print(student1.rate_lecture(reviewer1, 'Python', 6))

print(lecturer1.grades)

reviewer1.rate_hw(student1, 'Python', 10)
reviewer1.rate_hw(student1, 'Python', 9)

print(student1.grades)
