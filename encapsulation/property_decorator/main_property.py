from Student import *

oStudent1 = Student("Joe Schmoe")
oStudent2 = Student("Jane Smith")
oStudent3 = Student("John Doe", 105)

print(oStudent1.grade)
print(oStudent2.grade)
print(oStudent3.grade)

oStudent1.grade = 85
oStudent2.grade = 10
oStudent3.grade = 100
oStudent3.grade = 10
print(oStudent1.grade)
print(oStudent2.grade)
print(oStudent3.grade)
