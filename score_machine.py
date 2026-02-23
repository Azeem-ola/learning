# I am trying to know and confirm if i am now good at the python foundations

import sys

run_again = True

while run_again == True:

    print("====================")
    print("STUDENT RESULT MANAGER")
    print("1. Add new student\n2. View all results\n3. Search for a student\n4. Exit")
    print("====================")

    # i am starting to build each of the four options

    your_task = int(input("\n"))

    while your_task not in [1,2,3,4]:
        your_task = int(input("\nInput appropriately!\n"))
        continue

    # I am now starting to deal with the above options

    student_data = []

    def add_new():
        try:
            new_student = str(input("\nName\n"))
            math = int(input("\nMath score\n"))
            english = int(input("\nEnglish score\n"))
            science = int(input("\nSciences score\n"))
        except:
            print("Error! input appropriately!\n")

        student_scores = {f"\"{new_student}\": Name = {new_student}, Math = {math}, English = {english}, Sciences = {science}"}
        student_data.append(student_scores)
        total = math + english + science
        print(f"Total: {total}")
        average = total / 3
        print(f"Average score: {average}")
        if average >= 70 and average <= 100:
            print("A for excellent")
        elif average >= 60 and average < 70:
            print("B for very good")
        elif average >= 50 and average < 60:
            print("C for good")
        elif average >= 40 and average < 50:
            print("Pass")
        elif average < 40:
            print("Fail")
        print(student_data)


    # This is for the second option for the user

    def view():
        numbering = 0
        for numbering in range(1, len(student_data)):
            for data in student_data:
                numbering += 1
                print(f"{numbering}. data")


    # this is for the search student name which is the third option

    def search():
        try:
            student_search = str(input("Enter student's name\n"))
        except:
            print("Input appropriately!")
        if student_search in student_data:
            print(student_data[student_search])
        else:
            print("The input name is not found on the computer")


    def quit():
        run_again = False
        sys.exit("Bye!")

    if your_task == 1:
        add_new()

    elif your_task == 2:
        view()
    elif your_task == 3:
        search()
    elif your_task == 4:
        quit()


# import sys

# run_again = True

# while run_again == True:

#     print("====================")
#     print("Enter ....\n1. Add new student\n2. View all student\n3. Search for a student\n4. Exit")
#     print("====================")

#     your_input = int(input(""))
#     students = {}

#     while your_input not in [1,2,3,4]:
#         print("Enter ....\n1. Add new student\n2. View all student\n3. Search for a student\n4. Exit")
#         your_input = int(input(""))
#         continue

#     if your_input == 1:

#         name = input("\nEnter student's name\n")
#         math = int(input("Math score\n"))
#         english = int(input("English score\n"))
#         science = int(input("Science score\n"))
#         students[name] = {
#             name:{
#                 "math":math,
#                 "english":english,
#                 "science":science
#             }
#         }
#         total = math + english + science
#         print(f"Total: {total}")
#         average = total / 3
#         print(f"Average score: {average}")
#         if average >= 70 and average <= 100:
#             print("A for excellent")
#         elif average >= 60 and average < 70:
#             print("B for very good")
#         elif average >= 50 and average < 60:
#             print("C for good")
#         elif average >= 40 and average < 50:
#             print("Pass")
#         elif average < 40:
#             print("Fail")
#         print(students)

#     elif your_input == 2:
#         numbering = 0
#         for numbering in range(1, len(students)):
#             for data in students:
#                 numbering += 1
#                 print(f"{numbering}. {search_name}:math-{s["math"]},english- {s["english"]},science- {s["science"]}")

#     elif your_input == 3:
#         search_name = input("Enter student's name\n")
#         if search_name in students:
#             s = students[search_name]
#             print(f"{search_name}:math-{s["math"]},english- {s["english"]},science- {s["science"]}")

#         else:
#             print("Student data not found!")

#     elif your_input == 4:
#         run_again = False
#         sys.exit("Data safety is our priority!")