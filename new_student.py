# print("========== STUDENT GRADE MANAGER ==========")
# print("1. Add new student\n2. View all students\n3. calculate averages\n4. Find top and lowest student\n5. Update a student's score\n6. Delete a student\n7. Exit")

# your_input = int(input("Choose:"))
# while your_input not in [1,2,3,4,5,6,7]:
#     your_input = int(input("choose corretly:"))
#     continue

# student_dict = {}
# student_list = []

# if your_input == 1:
#     student_name = input("Your name:")
#     math_score = int(input("Math score:"))
#     science_score = int(input("Science score:"))
#     lang_score = int(input("Language score:"))

#     student_dict = {
#         student_name: [math_score, science_score, lang_score]
#     }
#     student_list += student_dict
#     student_list.append(student_dict)
#     for student in range(len(student_list)):
#         print(f"{student + 1}. {student_list[student]}")

# if your_input == 2:
#     for student in range(len(student_list)):
#         print(f"{student + 1}. {student_list[student]}")

# if your_input == 3:
#     student_average = (math_score + science_score + lang_score) / 3
#     average_store = []
#     average_store += student_average


print("Play TikTakToe")
print("       1        2         3")
print("       4        5         6")
print("       7        8         9")


print("|----------------------------|")
print("|        |         |         |")
print("|        |         |         |")
print("|============================|")
print("|        |         |         |")
print("|        |         |         |")
print("|============================|")
print("|        |         |         |")
print("|        |         |         |")
print("|____________________________|")

first_user  = int(input("Choose!"))
while first_user < 1 or first_user > 9:
    first_user  = int(input("Choose correctly!"))
if first_user == 1:
    print("|----------------------------|")
    print("|    X   |         |         |")
    print("|        |         |         |")
    print("|============================|")
    print("|        |         |         |")
    print("|        |         |         |")
    print("|============================|")
    print("|        |         |         |")
    print("|        |         |         |")
    print("|____________________________|")

elif first_user == 2:
    print("|----------------------------|")
    print("|        |     X   |         |")
    print("|        |         |         |")
    print("|============================|")
    print("|        |         |         |")
    print("|        |         |         |")
    print("|============================|")
    print("|        |         |         |")
    print("|        |         |         |")
    print("|____________________________|")

elif first_user == 3:
    print("|----------------------------|")
    print("|        |         |     X   |")
    print("|        |         |         |")
    print("|============================|")
    print("|        |         |         |")
    print("|        |         |         |")
    print("|============================|")
    print("|        |         |         |")
    print("|        |         |         |")
    print("|____________________________|")

elif first_user == 4:
    print("|----------------------------|")
    print("|        |         |         |")
    print("|        |         |         |")
    print("|============================|")
    print("|    X   |         |         |")
    print("|        |         |         |")
    print("|============================|")
    print("|        |         |         |")
    print("|        |         |         |")
    print("|____________________________|")

elif first_user == 5:
    print("|----------------------------|")
    print("|        |         |         |")
    print("|        |         |         |")
    print("|============================|")
    print("|        |    X    |         |")
    print("|        |         |         |")
    print("|============================|")
    print("|        |         |         |")
    print("|        |         |         |")
    print("|____________________________|")

elif first_user == 6:
    print("|----------------------------|")
    print("|        |         |         |")
    print("|        |         |         |")
    print("|============================|")
    print("|        |         |    X    |")
    print("|        |         |         |")
    print("|============================|")
    print("|        |         |         |")
    print("|        |         |         |")
    print("|____________________________|")

elif first_user == 7:
    print("|----------------------------|")
    print("|        |         |         |")
    print("|        |         |         |")
    print("|============================|")
    print("|        |         |         |")
    print("|        |         |         |")
    print("|============================|")
    print("|        |         |         |")
    print("|    X   |         |         |")
    print("|____________________________|")

elif first_user == 8:
    print("|----------------------------|")
    print("|        |         |         |")
    print("|        |         |         |")
    print("|============================|")
    print("|        |         |         |")
    print("|        |         |         |")
    print("|============================|")
    print("|        |         |         |")
    print("|        |    X    |         |")
    print("|____________________________|")

elif first_user == 9:
    print("|----------------------------|")
    print("|        |         |         |")
    print("|        |         |         |")
    print("|============================|")
    print("|        |         |         |")
    print("|        |         |         |")
    print("|============================|")
    print("|        |         |         |")
    print("|        |         |     X   |")
    print("|____________________________|")

available = [1,2,3,4,5,6,7,8,9].remove(first_user)

second_user = int(input("choose!"))
while second_user not in available:
    print("The slot you're trying to pick is not available")
    continue
