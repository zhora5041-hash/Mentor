class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def add_courses(self, course_name):
        if course_name not in self.finished_courses:
            self.finished_courses.append(course_name)

    def avg_grade(self):
        all_grades = [grade for grades in self.grades.values() for grade in grades]
        return sum(all_grades) / len(all_grades) if all_grades else 0

    def __str__(self):
        courses_in_progress = ', '.join(self.courses_in_progress)
        finished = ', '.join(self.finished_courses)
        return (f'Имя: {self.name}\n'
                f'Фамилия: {self.surname}\n'
                f'Средняя оценка за домашние задания: {self.avg_grade():.1f}\n'
                f'Курсы в процессе изучения: {courses_in_progress}\n'
                f'Завершенные курсы: {finished}')

    def __lt__(self, other):
        return self.avg_grade() < other.avg_grade()


class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []


class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def avg_grade(self):
        all_grades = [grade for grades in self.grades.values() for grade in grades]
        return sum(all_grades) / len(all_grades) if all_grades else 0

    def __str__(self):
        return (f'Имя: {self.name}\n'
                f'Фамилия: {self.surname}\n'
                f'Средняя оценка за лекции: {self.avg_grade():.1f}')

    def __lt__(self, other):
        return self.avg_grade() < other.avg_grade()


class Reviewer(Mentor):
    def rate_hw(self, student, course, grade):
        if not isinstance(student, Student):
            return 'Ошибка'
        if course not in self.courses_attached or course not in student.courses_in_progress:
            return 'Ошибка'
        if not 1 <= grade <= 10:
            return 'Ошибка'
        student.grades.setdefault(course, [])
        student.grades[course].append(grade)
        return 'OK'

    def __str__(self):
        return f'Имя: {self.name}\nФамилия: {self.surname}'


student1 = Student('Анна', 'Смирнова', 'жен')
student2 = Student('Борис', 'Петров', 'муж')

lecturer1 = Lecturer('Иван', 'Иванов')
lecturer2 = Lecturer('Пётр', 'Петров')

reviewer1 = Reviewer('Ольга', 'Сидорова')
reviewer2 = Reviewer('Дмитрий', 'Кузнецов')


student1.courses_in_progress += ['Python', 'Git']
student1.finished_courses += ['Введение в программирование']

student2.courses_in_progress += ['Python', 'SQL']
student2.finished_courses += ['Алгоритмы и структуры данных']

lecturer1.courses_attached += ['Python', 'Git']
lecturer2.courses_attached += ['Python', 'SQL']

reviewer1.courses_attached += ['Python', 'Git']
reviewer2.courses_attached += ['Python', 'SQL']

reviewer1.rate_hw(student1, 'Python', 10)
reviewer1.rate_hw(student1, 'Git', 9)

reviewer2.rate_hw(student2, 'Python', 8)
reviewer2.rate_hw(student2, 'SQL', 7)

def rate_lecture(self, lecturer, course, grade):
    if not isinstance(lecturer, Lecturer):
        return 'Ошибка'
    if course not in lecturer.courses_attached or course not in self.courses_in_progress:
        return 'Ошибка'
    if not 1 <= grade <= 10:
        return 'Ошибка'
    lecturer.grades.setdefault(course, [])
    lecturer.grades[course].append(grade)
    return 'OK'

Student.rate_lecture = rate_lecture 

student1.rate_lecture(lecturer1, 'Python', 9)
student1.rate_lecture(lecturer1, 'Git', 8)

student2.rate_lecture(lecturer2, 'Python', 7)
student2.rate_lecture(lecturer2, 'SQL', 6)

print('=== Студенты ===')
print(student1)
print()
print(student2)

print('\n=== Лекторы ===')
print(lecturer1)
print()
print(lecturer2)

print('\n=== Ревьюеры ===')
print(reviewer1)
print()
print(reviewer2)

print('\n=== Сравнение (полиморфизм) ===')
print(f'student1 < student2: {student1 < student2}')
print(f'lecturer1 < lecturer2: {lecturer1 < lecturer2}')


def average_student_grade_by_course(students, course):
    total_sum = 0
    count = 0
    for student in students:
        if course in student.grades:
            total_sum += sum(student.grades[course])
            count += len(student.grades[course])
    return total_sum / count if count > 0 else 0


def average_lecturer_grade_by_course(lecturers, course):
    total_sum = 0
    count = 0
    for lecturer in lecturers:
        if course in lecturer.grades:
            total_sum += sum(lecturer.grades[course])
            count += len(lecturer.grades[course])
    return total_sum / count if count > 0 else 0


students_list = [student1, student2]
lecturers_list = [lecturer1, lecturer2]

courses_to_check = ['Python', 'Git', 'SQL']

print('\n=== Средние оценки по курсам (студенты) ===')
for course in courses_to_check:
    avg = average_student_grade_by_course(students_list, course)
    print(f'{course}: {avg:.1f}')

print('\n=== Средние оценки по курсам (лекторы) ===')
for course in courses_to_check:
    avg = average_lecturer_grade_by_course(lecturers_list, course)
    print(f'{course}: {avg:.1f}')
