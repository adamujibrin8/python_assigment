print("PLEASE FIELD THE FORM")
 # Create a tuple for student ID
student_id = int(input("enter your ID"))
# Ask for student name and course
student_name = str(input("Enter your name: "))
student_course = str(input("Enter your course: "))
# # Store student details in a dictionary
student_details = {
    "name":student_name,\
    "course": student_course,
    "age": 24,
    "reg_no": "CIT/23/CSC/1025",
    "cgpa": 4.21,
    "graduation_status": "undergraduate_student"
}

# # Add student dictionary into a list
student = []
student.append(student_details)

# # Store course in a set
course = {student_course}

 # Display all data neatly
print("YOU ARE WELL COME",student_name)
print("NICE",student_name, "BECAUSE",student_course,"IS A GOOD"  "COURSE")
print("SO",student_name,"YOUR ID IS :",student_id)
print()
print("Student Details:", student)
print("Course:", course)