from practice import *
Azeem = create_account(9044788053, 1000, "Azeem", 2006)
Faisat = create_account(9136579108, 1500, "Faisat", 2008)

# Azeem.GetBalance(2006)
# Faisat.GetBalance(2008)

# Azeem.Deposit(200, 2006)
# Faisat.Deposit(150)


# Azeem.withdraw(500, 2006)
# Azeem.GetBalance(2006)

Azeem.transfer(200, Faisat, 2006)