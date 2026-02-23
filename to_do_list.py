from sys import exit

print("")

print("input Tasks!\n")
your_task = input("")
my_task = [your_task]

finished = int(input("Add another\n1 for yes\n0 for no\n"))

while finished not in [1, 0]:
    finished = int(input("Add another\n1 for yes\n0 for no"))

while finished == 0:
    print(your_task)
    break

while finished == 1:
    my_task.append(input("Add\n"))
    print("Quit?\n")
    quit = int(input("1 for yes\n0 for no\n"))
    while quit == 0:
        my_task.append(input("Add\n"))
        print("Quit?\n")
        quit = int(input("1 for yes\n0 for no\n"))
    
    while quit == 1:
        print(my_task)
        break
    break


task_number = len(my_task)


number = 0

for number in range(0, task_number):
    for task in my_task:
        number += 1
        print(str(number) + ". " + task)
    break        

# The following are for the menu option

print("\nMenu\n")
print("1 for Add\n")
print("2 for Remove\n")
print("3 for View\n")
print("4 for delete\n")

your_menu = int(input("\n"))

while your_menu not in [1, 2, 3, 4]:
    your_menu = int(input("Enter\n"))
    break
if your_menu == 1:
    my_task.append(input("\n"))
    number = 0

    for number in range(0, task_number):
        for task in my_task:
            number += 1
            print(str(number) + ". " + task)
        break

elif your_menu == 2:
    remove = int(input("which number\n"))
    reremove = remove - 1
    my_task.pop(reremove)
    number = 0

    for number in range(0, task_number):
        for task in my_task:
            number += 1
            print(str(number) + ". " + task)
        break
elif your_menu == 3:
    number = 0

    for number in range(0, task_number):
        for task in my_task:
            number += 1
            print(str(number) + ". " + task)
        break
elif your_menu == 4:
    my_task.clear()
    print("Your to-do list is now empty!")
