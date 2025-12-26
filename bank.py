import random

account={}

def generate_account_number():
    return str(random.randint(100000, 999999))

def create_account():
    print("\n--- PASS 1 ACCOUNT OPENING ----")
    name=input("enter your name")
    dob=int(input("enter your DATE OF BIRTH (DD-MM-YYYY)"))
    mobileno=int(input("enter your mobile number"))

    acc_no=generate_account_number()
    account[acc_no]={
        'name': name,
        'dob': dob,
        'mobileno': mobileno,
        'balance': 0,
    }
    print("\n Account Created Successfully")
    print(" Your Account Number is: ",acc_no)


def deposit_amount():
    print("\n--- PASS 2 DEPOSIT AMOUNT----")
    acc_no=input("enter your account number")
    if acc_no in account:
        amount=float(input("enter your deposit amount"))
        account[acc_no]['balance']+=amount
        print("\n AMOUNT DEPOSITED SUCCESSFULLY")
        print("Available balance is: ",account[acc_no]['balance'])
    else:
        print("\n Invaild Account Number")

def withdraw_amount():
    print("\n--- PASS 3 WITHDRAW AMOUNT----")
    acc_no = input("enter your account number")
    if acc_no in account:
        amount=float(input("enter your withdraw amount"))
        if amount<= account[acc_no]['balance']:
            account[acc_no]['balance']-=amount
            print("\n WITHDRAW AMOUNT SUCCESSFULLY")
            print("Available balance is: ",account[acc_no]['balance'])
        else:
            print("Insufficient balance!")
    else:
        print("\n Invaild Account Number")


def balance_enquiry():
    print("\n--- PASS 4 BALANCE Enquiry AMOUNT----")
    acc_no = input("enter your account number")
    if acc_no in account:
        print("\n ----ACCOUNT DETAILS----")
        print("Name: ",account[acc_no]['name'])
        print("DOB: ",account[acc_no]['dob'])
        print("MobileNo: ",account[acc_no]['mobileno'])
        print("Balance: ",account[acc_no]['balance'])
    else:
        print("\n Invaild Account Number")


while True:
    print("/n ==== BANKING SYSTEM")
    print("1. Pass 1 - Account Open")
    print("2. Pass 2 - Deposit Amount")
    print("3. Pass 3 - Withdraw Amount")
    print("4. Pass 4 - Balance Enquiry")
    print("5. Exit")

    choice=int(input("Enter your choice"))

    if choice==1:
        create_account()
    elif choice==2:
        deposit_amount()
    elif choice==3:
        withdraw_amount()
    elif choice==4:
        balance_enquiry()
    elif choice==5:
        print("\nThank You using this Banking System")
        print("Exiting Program")
        break
    else:
        print("Invalid Choice Try again")



