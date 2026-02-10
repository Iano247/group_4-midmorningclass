# Student Management System
# Comprehensive Python Exercise

from validation import validate_email, validate_phone

# ------------------------------------------------------------
# PART 5: FUNCTIONS
# ------------------------------------------------------------

def calculate_bonus(marks):
    """Calculate 10% bonus marks"""
    return marks * 0.10

def calculate_grade(marks):
    """Return grade based on marks"""
    if 80 <= marks <= 100:
        return "A"
    elif 70 <= marks <= 79:
        return "B"
    elif 60 <= marks <= 69:
        return "C"
    elif 50 <= marks <= 59:
        return "D"
    else:
        return "Fail"

# ------------------------------------------------------------
# PART 6: ENCAPSULATION (CLASS)
# ------------------------------------------------------------

class Student:
    def __init__(self, name, age, marks, email, phone):
        self.name = name
        self.age = age
        self.__marks = marks  # private attribute
        self.email = email
        self.phone = phone

    # getter
    def get_marks(self):
        return self.__marks

    # setter
    def set_marks(self, new_marks):
        if new_marks >= 0:
            self.__marks = new_marks

    def display(self):
        print("\nStudent Info")
        print("Name:", self.name)
        print("Age:", self.age)
        print("Marks:", self.__marks)
        print("Email:", self.email)
        print("Phone:", self.phone)

# ------------------------------------------------------------
# PART 7: POLYMORPHISM
# ------------------------------------------------------------

class RegularStudent(Student):
    def calculate_fees(self):
        return 10000

class ScholarshipStudent(Student):
    def calculate_fees(self):
        return 5000

# ------------------------------------------------------------
# PART 4: LOOP + LIST STORAGE
# ------------------------------------------------------------

students = []

for i in range(3):
    print(f"\nEnter details for student {i+1}")

    # PART 1: VARIABLES & DATA TYPES
    name = input("Enter name: ")

    # PART 9: EXCEPTION HANDLING
    try:
        age = int(input("Enter age: "))
    except:
        print("Invalid age. Setting to 0")
        age = 0

    try:
        marks = float(input("Enter marks: "))
    except:
        print("Invalid marks. Setting to 0")
        marks = 0.0

    email = input("Enter email: ")
    while not validate_email(email):
        print("Invalid email format")
        email = input("Re-enter email: ")

    phone = input("Enter phone (10 digits): ")
    while not validate_phone(phone):
        print("Invalid phone format")
        phone = input("Re-enter phone: ")

    # show data types
    print("\nData types:")
    print(type(name), type(age), type(marks), type(email))

    # ------------------------------------------------------------
    # PART 2: OPERATORS
    # ------------------------------------------------------------

    bonus = calculate_bonus(marks)
    total_marks = marks + bonus
    passed = total_marks >= 50

    print("Bonus:", bonus)
    print("Total marks:", total_marks)
    print("Passed:", passed)

    # ------------------------------------------------------------
    # PART 3: CONDITIONALS
    # ------------------------------------------------------------

    grade = calculate_grade(total_marks)
    print("Grade:", grade)

    # choose student type
    choice = input("Is scholarship student? (yes/no): ").lower()

    if choice == "yes":
        student = ScholarshipStudent(name, age, total_marks, email, phone)
    else:
        student = RegularStudent(name, age, total_marks, email, phone)

    print("Fees:", student.calculate_fees())

    students.append(student)

# ------------------------------------------------------------
# DISPLAY ALL STUDENTS
# ------------------------------------------------------------

print("\n===== ALL STUDENTS =====")
for s in students:
    s.display()
