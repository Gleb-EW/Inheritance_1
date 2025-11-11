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

    def average_grade(self):
        total = sum(sum(grades) for grades in self.grades.values())
        count = sum(len(grades) for grades in self.grades.values())
        return total / count if count != 0 else 0

    def __str__(self):
        courses_in_progress = ', '.join(self.courses_in_progress)
        finished_courses = ', '.join(self.finished_courses)
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за домашние задания: {self.average_grade():.1f}\n"
                f"Курсы в процессе изучения: {courses_in_progress}\n"
                f"Завершенные курсы: {finished_courses}")

    def __lt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade() < other.average_grade()


class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []
        self.grades = {}

    def __str__(self):
        return f"Имя: {self.name}\nФамилия: {self.surname}"


class Lecturer(Mentor):
    def average_grade(self):
        total = sum(sum(grades) for grades in self.grades.values())
        count = sum(len(grades) for grades in self.grades.values())
        return total / count if count != 0 else 0

    def __str__(self):
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за лекции: {self.average_grade():.1f}")

    def __lt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.average_grade() < other.average_grade()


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


# Создаем экземпляры
student1 = Student('Alice', 'Smith', 'Ж')
student2 = Student('Bob', 'Brown', 'М')
student1.courses_in_progress += ['Python', 'Git']
student2.courses_in_progress += ['Python', 'Git']
student1.finished_courses += ['Введение в программирование']
student2.finished_courses += ['Введение в программирование']

lecturer1 = Lecturer('Ivan', 'Ivanov')
lecturer2 = Lecturer('Olga', 'Petrova')
lecturer1.courses_attached += ['Python']
lecturer2.courses_attached += ['Git']

reviewer1 = Reviewer('Peter', 'Parker')
reviewer2 = Reviewer('Mary', 'Johnson')
reviewer1.courses_attached += ['Python']
reviewer2.courses_attached += ['Git']

# Оценки студентов лекторам
student1.rate_lecture(lecturer1, 'Python', 10)
student1.rate_lecture(lecturer2, 'Git', 9)
student2.rate_lecture(lecturer1, 'Python', 8)
student2.rate_lecture(lecturer2, 'Git', 7)

# Оценки ревьюеров студентам
reviewer1.rate_hw(student1, 'Python', 10)
reviewer1.rate_hw(student2, 'Python', 9)
reviewer2.rate_hw(student1, 'Git', 8)
reviewer2.rate_hw(student2, 'Git', 7)

# Функция для средней оценки студентов по курсу
def avg_grade_students(students, course):
    total, count = 0, 0
    for student in students:
        if course in student.grades:
            total += sum(student.grades[course])
            count += len(student.grades[course])
    return total / count if count != 0 else 0

# Функция для средней оценки лекторов по курсу
def avg_grade_lecturers(lecturers, course):
    total, count = 0, 0
    for lecturer in lecturers:
        if course in lecturer.grades:
            total += sum(lecturer.grades[course])
            count += len(lecturer.grades[course])
    return total / count if count != 0 else 0
