def calculate_average(grades: dict):
    all_grades_list = sum(grades.values(), [])
    if all_grades_list:
        grade_avg = sum(all_grades_list) / len(all_grades_list)
    else:
        grade_avg = 0
    return grade_avg


# Задание №4
def calculate_students_average(students: list, course):
    all_course_grades = {}
    grades_list = []
    for student in students:
        if course in student.grades:
            grades_list.extend(student.grades[course])
    all_course_grades = {course: grades_list}
    print(str(calculate_average(all_course_grades)))
    return calculate_average(all_course_grades)


# Задание №4
def calculate_lecturers_average(lecturers: list, course):
    all_course_grades = {}
    grades_list = []
    for lecturer in lecturers:
        if course in lecturer.grades:
            grades_list.extend(lecturer.grades[course])
    all_course_grades = {course: grades_list}
    print(str(calculate_average(all_course_grades)))
    return calculate_average(all_course_grades)


class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def rate_lecture(self, lecturer, course, grade):  # Задание №2
        if isinstance(lecturer,
                      Lecturer) and course in lecturer.courses_attached and course in self.courses_in_progress and 1 <= grade <= 10:
            if course in lecturer.grades:
                lecturer.grades[course] += [grade]

            else:
                lecturer.grades[course] = [grade]
        else:
            return 'Ошибка'

    def __str__(self):  # Задание №3
        return (f'Имя: {self.name}\n'
                f'Фамилия: {self.surname}\n'
                f'Средняя оценка за домашние задания: {str(calculate_average(self.grades))}\n'
                f'Курсы в процессе изучения: {", ".join(self.courses_in_progress)}\n'
                f'Завершенные курсы: {", ".join(self.finished_courses)}')

    def __eq__(self, other):  # Задание №3
        if isinstance(other, Student):
            if calculate_average(self.grades) == calculate_average(other.grades):
                return True
            else:
                return False
        else:
            return "Нельзя сравнивать объекты разных типов"

    def __gt__(self, other):  # Задание №3
        if isinstance(other, Student):
            if calculate_average(self.grades) > calculate_average(other.grades):
                return True
            else:
                return False
        else:
            return "Нельзя сравнивать объекты разных типов"

    def __lt__(self, other):  # Задание №3
        if isinstance(other, Student):
            if calculate_average(self.grades) < calculate_average(other.grades):
                return True
            else:
                return False
        else:
            return "Нельзя сравнивать объекты разных типов"


class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []

    def rate_hw(self, student, course, grade):
        if isinstance(self, Reviewer):  # Задание №2
            if isinstance(student,
                          Student) and course in self.courses_attached and course in student.courses_in_progress:
                if course in student.grades:
                    student.grades[course] += [grade]
                else:
                    student.grades[course] = [grade]
            else:
                return 'Ошибка'
        else:
            return 'Ошибка'


# Задание №1
class Reviewer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)

    def __str__(self):  # Задание №3
        return (f'Имя: {self.name}\n'
                f'Фамилия: {self.surname}')


# Задание №1
class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}  # Задание №2

    def __str__(self):  # Задание №3
        return (f'Имя: {self.name}\n'
                f'Фамилия: {self.surname}\n'
                f'Средняя оценка за лекции: {str(calculate_average(self.grades))}')

    def __eq__(self, other):  # Задание №3
        if isinstance(other, Lecturer):
            if calculate_average(self.grades) == calculate_average(other.grades):
                return True
            else:
                return False
        else:
            return "Нельзя сравнивать объекты разных типов"

    def __gt__(self, other):  # Задание №3
        if isinstance(other, Lecturer):
            if calculate_average(self.grades) > calculate_average(other.grades):
                return True
            else:
                return False
        else:
            return "Нельзя сравнивать объекты разных типов"

    def __lt__(self, other):  # Задание №3
        if isinstance(other, Lecturer):
            if calculate_average(self.grades) < calculate_average(other.grades):
                return True
            else:
                return False
        else:
            return "Нельзя сравнивать объекты разных типов"


# Задание №1
# lecturer = Lecturer('Иван', 'Иванов')
# reviewer = Reviewer('Пётр', 'Петров')
# print(isinstance(lecturer, Mentor))  # True
# print(isinstance(reviewer, Mentor))  # True
# print(lecturer.courses_attached)  # []
# print(reviewer.courses_attached)  # []

# Задание №2
lecturer = Lecturer('Иван', 'Иванов')
lecturer2 = Lecturer('Иван2', 'Иванов2')

reviewer = Reviewer('Пётр', 'Петров')
reviewer2 = Reviewer('Пётр2', 'Петров2')

student1 = Student('Алёхина', 'Ольга', 'Ж')
student2 = Student('Алёхина2', 'Ольга2', 'Ж')

student1.courses_in_progress += ['Python', 'Java', 'C++']
student2.courses_in_progress += ['Python', 'Java', 'C++']

lecturer.courses_attached += ['Python', 'C++']
lecturer2.courses_attached += ['Python']
reviewer.courses_attached += ['Python', 'C++']

reviewer.rate_hw(student1, 'Python', 10)
reviewer.rate_hw(student1, 'Python', 8)
reviewer.rate_hw(student2, 'Python', 9)

reviewer.rate_hw(student1, 'C++', 10)
reviewer.rate_hw(student1, 'C++', 8)
reviewer.rate_hw(student2, 'C++', 11)

print(student1.rate_lecture(lecturer, 'Python', 7))  # None
print(student1.rate_lecture(lecturer, 'Java', 8))  # Ошибка
print(student1.rate_lecture(lecturer, 'C++', 8))  # Ошибка
print(student1.rate_lecture(reviewer, 'Python', 6))  # Ошибка

print(student2.rate_lecture(lecturer, 'Python', 8))  # None
print(student2.rate_lecture(lecturer, 'Java', 9))  # Ошибка
print(student2.rate_lecture(lecturer, 'C++', 9))  # Ошибка
print(student2.rate_lecture(reviewer, 'Python', 7))  # Ошибка

print(student2.rate_lecture(lecturer2, 'Python', 2))  # None
print(student2.rate_lecture(lecturer2, 'Java', 2))  # Ошибка
print(student2.rate_lecture(lecturer2, 'C++', 2))  # Ошибка
print(student2.rate_lecture(reviewer2, 'Python', 2))  # Ошибка

print(lecturer.grades)  # {'Python': [7]}

# Задание №3
print(reviewer)
print(lecturer)
print(student1)

calculate_students_average([student1, student2], 'Python')
calculate_students_average([student1, student2], 'C++')

calculate_lecturers_average([lecturer, lecturer2], 'Python')
calculate_lecturers_average([lecturer, lecturer2], 'C++')
print(str(lecturer.courses_attached))
print(str(lecturer.grades))
