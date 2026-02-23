from practice import *


zero = random.choice("1234567890")
one = random.choice("1234567890")
two = random.choice("1234567890")
three = random.choice("1234567890")
four = random.choice("1234567890")
five = random.choice("1234567890")
six = random.choice("1234567890")
seven = random.choice("1234567890")
eight = random.choice("1234567890")
nine = random.choice("1234567890")
account_number = f"{zero}{one}{two}{three}{four}{five}{six}{seven}{eight}{nine}"
second_number = f"{zero}{one}{two}{three}{four}{five}{six}{seven}{eight}{nine}"




Your_name = input("Enter your name:")
second_name = input("Enter your name 'Second account':")
Your_pin = int(input("Create a four digit pin:"))
while type(Your_pin) is not int or Your_pin > 9999:
    Your_pin = int(input("Enter correctly:"))
    break
second_pin = int(input("Create a four digit pin 'Second account':"))
while type(second_pin) is not int or second_pin > 9999:
    second_pin = int(input("Enter correctly:"))
    break

Azeem = create_account(account_number, 1000, Your_name, Your_pin)
Akeem = create_account(second_number, 2000, second_name, second_pin)

Azeem.GetBalance()
Akeem.GetBalance()

Azeem.Deposit(200)
Akeem.Deposit(100)

Azeem.transfer(200, Akeem)