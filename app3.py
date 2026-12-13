import math
course = "pytHon prograMMing"
upper_case = course.upper()
lower_case = course.lower()
title_case = course.title()
print(upper_case)
print(lower_case)
print(title_case)
course2 = "     pytHon prograMMing"
# remove white strip
print(course2.strip)
print(course.find("pro"))
print(course.replace("p", "j"))
print("pro" in course)
print("swift" not in course)

# 3 types of numbers
x = 1
x = 1.9
x = 1 + 2j

print(10 + 3)
print(10 - 3)
print(10 / 3)
print(10 * 3)
print(10 // 3)
print(10 % 3)
print(10 ** 3)

print(round(2.9))
print(abs(-2.9))

ceil_num = math.ceil(2.2)
print(ceil_num)


x = input("x: ")
y = x + 1
