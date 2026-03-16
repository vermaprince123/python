# basic of variables
import math
students_count = 1000
rating = 2.12
is_published = False
courses_name = "python program"
print(students_count)


# string
courses = "python"
message = """
hi prince
"""
print(len(courses))
print(courses[0])
print(courses[-1])
print(courses[0:3])
print(courses[0:])
print(courses[:3])
print(courses[:])


# escape sequence
# \", \', \\, \n
courses = "python \"program\" "
print(courses)

# formating string
first = "prince"
last = "verma"
full = first + " " + last
full = f"{first} {last}"
print(full)


# string methods
courses = " python Program"
print(courses.upper())
print(courses.lower())
print(courses.title())
print(courses.strip())
print(courses.lstrip())
print(courses.rstrip())
print(courses.find("py"))
print(courses.replace("p", "j"))
print("p" in courses)
print("p" not in courses)


# numbers
x = 1
x = 1.1
x = 12 + 12j
print(x)
print(10+2)
print(10-2)
print(10*2)
print(10/2)
print(10//2)
print(10 % 2)
print(10 ** 2)
x += 10

# number method
print(round(2.9))
print(abs(-2.9))
print(math.ceil(2.2))
print(math.floor(2.2))

# type conversion
# x = input("x:")
# y = int(x)+1
# float, bool, str function
# print(y)
# print(type(x))

# falsy value
# "", 0, None, False
print(bool(None))
