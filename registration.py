registration_counter = 50000
def student_registration():
    global registration_counter
    registration_counter +=1
    date = input("Enter the registration date (dd/mm/yy):")
    student_ID = input("Enter the student ID:")
    student_name = input("Enter the student name:")
    course_name = input("Enter the course name:")
    return date,student_ID,student_name,registration_counter,course_name

date,student_ID,student_name,registration_counter,course_name = student_registration()

print("\nprinting student registration information:")
print(f"date: {date}")
print(f"student ID: {student_ID}")
print(f"student name: {student_name}")
print(f"course name: {course_name}")
print(f"registration ID: {registration_counter}")



