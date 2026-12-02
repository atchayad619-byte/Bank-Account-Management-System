accounts = {}

# -------- Module 1: User Registration --------
print("User Registration")
name = input("Name: ")
acc = int(input("Account No: "))
aadhaar = input("Aadhaar No: ")

accounts[acc] = 0
print("Registered Successfully\n")

# -------- Module 6: User Choice (Menu) --------
while True:
    print("\n1.Deposit  2.Withdraw  3.Balance  4.Exit")
    ch = int(input("Enter choice: "))

    # -------- Module 3: Deposit --------
    if ch == 1:
        acc = int(input("Enter Account No: "))
        amt = int(input("Enter Amount: "))
        if acc in accounts:
            accounts[acc] += amt
            print("Balance:", accounts[acc])
        else:
            print("Account not found")

    # -------- Module 4: Withdraw --------
    elif ch == 2:
        acc = int(input("Enter Account No: "))
        amt = int(input("Enter Amount: "))
        if acc in accounts:
            if accounts[acc] >= amt:
                accounts[acc] -= amt
                print("Balance:", accounts[acc])
            else:
                print("Insufficient balance")
        else:
            print("Account not found")

    # -------- Module 5: Balance Enquiry --------
    elif ch == 3:
        acc = int(input("Enter Account No: "))
        if acc in accounts:
            print("Balance:", accounts[acc])
        else:
            print("Account not found")

    # Exit
    elif ch == 4:
        print("Thank You")
        break

    else:
        print("Invalid choice")