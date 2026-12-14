class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def add_courses(self, course_name):
        self.finished_courses.append(course_name)

    def rate_lecture(self, lecturer, course, grade):
        if not isinstance(lecturer, Lecturer):
            return 'Ошибка'
        if course not in lecturer.courses_attached or course not in self.courses_in_progress:
            return 'Ошибка'
        if not 1 <= grade <= 10:
            return 'Ошибка'
        lecturer.grades.setdefault(course, [])
        lecturer.grades[course].append(grade)


class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []


class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}


class Reviewer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)

    def rate_hw(self, student, course, grade):
        """Ревьюер оценивает домашнюю работу студента (от 1 до 10)."""
        if not isinstance(student, Student):
            return 'Ошибка'
        if course not in self.courses_attached or course not in student.courses_in_progress:
            return 'Ошибка'
        if not 1 <= grade <= 10:
            return 'Ошибка'
        student.grades.setdefault(course, [])
        student.grades[course].append(grade)


lecturer = Lecturer('Иван', 'Иванов')
reviewer = Reviewer('Пётр', 'Петров')
student = Student('Алёхина', 'Ольга', 'Ж')

student.courses_in_progress += ['Python', 'Java']
lecturer.courses_attached += ['Python', 'C++']
reviewer.courses_attached += ['Python', 'C++']

print(student.rate_lecture(lecturer, 'Python', 7))   
print(student.rate_lecture(lecturer, 'Java', 8))     
print(student.rate_lecture(lecturer, 'C++', 8))      
print(student.rate_lecture(reviewer, 'Python', 6))   

print(lecturer.grades) 

reviewer.rate_hw(student, 'Python', 10)
reviewer.rate_hw(student, 'Python', 9)
print(student.grades)  
