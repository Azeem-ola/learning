# i want to try to build a bank account that is an upgrade to the one i watched in the dave gray tutorial

import random

class create_account:
    def __init__(self, AcctNumber, InitialBalance, AccountName, AcctPin):
        
        self.balance = InitialBalance
        self.name = AccountName
        self.number = AcctNumber
        self.pin = AcctPin
        print(f"Dear {AccountName}, you have successfully created a Zeem account and your Account Number is {AcctNumber}. Your Account comes with a sum of {self.balance:.2f}")


    def GetBalance(self, YourPin):
        if YourPin != self.pin:
            print("Incorrect Pin")
        else:
            print(f"Account '{self.name}', with Account number '{self.number}, your balance is {self.balance:.2f}'")


    def Deposit(self, Amount, YourPin):
        if YourPin != self.pin:
            print("Incorrect Pin")
        else:
            self.balance = Amount + self.balance
            print(f"You have successfully deposited a sum of {Amount:.2f} to your account and your current balance is {self.balance:.2f}")
            self.GetBalance(YourPin)

    def withdraw(self, Amount, YourPin):
        if YourPin != self.pin:
            print("Incorrect Pin")
        else:
            if  self.balance >= Amount:
                self.balance = self.balance - Amount
                print(f"withdrawal of {Amount} has been completed ✅\n")
                self.GetBalance(YourPin)
                
            else:
                print(f"Couldn't complete this withdrawal, insufficient fund")

    def transfer(self, Amount, receiver, YourPin):
        if self.pin != YourPin:
            print("Incorrect Pin")
        else:
            if self.balance >= Amount:
                self.withdraw(Amount, YourPin)
                receiver.Deposit(Amount, YourPin)
            else:
                print("Print insufficient fund.")
                self.GetBalance(YourPin)