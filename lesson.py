
import sys 

list_storage = []
dict_storage = {}
total_cost = 0

run_always = True
while run_always == True:

    print("1. Add expense\n2. Calculate total cost\n3. Cost of each item\n4. Remove item\n5. Clear\n")
    your_input = int(input("Input:"))

    while your_input not in [1, 2, 3, 4, 5]:
        your_input = int(input("Input:"))
        continue

    if your_input == 1:
        material = input("Enter material name:")
        mat_cost = int(input("$How much is it:"))
        total_cost += mat_cost
        dict_storage = {
            material: mat_cost
        }
        list_storage.append(dict_storage)
        print(list_storage)
        print(f"Your total cost is {total_cost}")

    elif your_input == 2:
        print(f"Your currnent total cost is: {total_cost}")

    elif your_input == 3:
        for mat in range(len(list_storage)):
            print(f"{mat + 1}. {list_storage[mat]}")


    elif your_input == 4:
        for mat in range(len(list_storage)):
            print(f"{mat + 1}. {list_storage[mat]}")
        remove_mat = int(input("Choose the number you're willing to remove:"))
        remove = remove_mat - 1
        list_storage.pop(remove)
        print("Your new list is:")
        for mat in range(len(list_storage)):
            print(f"{mat + 1}. {list_storage[mat]}")

    elif your_input == 5:
        for mat in range(len(list_storage)):
            print(f"{mat + 1}. {list_storage[mat]}")
        are_You_sure = int(input("1. Yes\n2. No"))
        if are_You_sure == 1:
            list_storage.clear()
            print("you have successfully cleared your item list!")
        elif are_You_sure == 2:
            for mat in range(len(list_storage)):
                print(f"{mat + 1}. {list_storage[mat]}")
    
    print("Run again?")
    start_again = int(input("1. Yes\n2. No"))
    if start_again == 1:
        continue
    elif start_again == 2:
        break
    break

sys.exit("Bye for now!")