import csv
class Student:

    def __init__(self, name, maths, science, english):
        self.name = name
        self.maths = maths
        self.science = science
        self.english = english

    @property
    def average(self):
        return round((self.maths + self.science + self.english) / 3, 2)

    @property
    def grade(self):

        if self.average >= 80:
            return "A"

        elif self.average >= 60:
            return "B"

        elif self.average >= 40:
            return "C"

        else:
            return "F"

students = []       # empty list to store all objects

with open('students.csv', 'r') as file:
    reader = csv.DictReader(file)
    for row in reader:
        student = Student(
            row['name'],
            int(row['maths']),       # convert string → int
            int(row['science']),
            int(row['english'])
        )
        students.append(student)     # add object to list

# Now print all students
for s in students:
    print(f"{s.name} | Average: {s.average} | Grade: {s.grade}")



with open('result.csv', 'w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(['name', 'average', 'grade'])    # header row
    for s in students:
        writer.writerow([s.name, s.average, s.grade])

print("result.csv generated successfully!")




























































# class Student:

#     def __init__(self, name, maths, science, english):
#         self.name = name
#         self.maths = maths
#         self.science = science
#         self.english = english

#     def calculate_average(self):
#         average = (self.maths + self.science + self.english) / 3
#         return average

#     def get_grade(self):
#         average = self.calculate_average()

#         if average >= 80:
#             return "A"

#         elif average >= 60:
#             return "B"

#         elif average >= 40:
#             return "C"

#         else:
#             return "F"


# # Testing

# student1 = Student("Akarsh", 90, 85, 80)

# print("Average:", student1.calculate_average())
# print("Grade:", student1.get_grade())