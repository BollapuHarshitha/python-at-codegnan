# user table
users ={1234:{'name': "Harshitha", "Email":'bollapuharshithareddy@gmail.com', 'balance': 500000, 'password':'12345'},}
{1235:{'name': "Harshi", "Email":'bollapuharshitha@gmail.com', 'balance': 100000, 'password':'1235'},}


# services
def register(name:str,email:str,intial_deposit:int,password:str):
    pass

def login(account:int,password:str)->bool:
    pass

# balance function defination
def balance(account:int)->int:
    pass

# withdraw function defination
def withdraw(account:int,withdraw_amount:int)->str:
    pass

# deposit function defination
def deposite(account:int,deposit_amount:int):
    pass
# Transfer function defination
def transfer(sender:int, receiver:int,transfer_amount:int):
    pass

# Ministatement function defination
def ministatement(account:int):
    pass

# logout function defination
def logout():
    pass

# main
if__name__=="__main__":
    
print("Welcome to the small scale bank")
print("1. Register \n 2. Login")
choice = int(input("select your choice:"))

# calling register function
if choice ==1:
    print("Register page under development process....")

# calling login function
elif choice ==2:
    account =int(input("Enter your account numbere:"))
    password= input("Enter your password:")
    login_val = login(account=account,password=password)

    while login_val:
        print("The small scale bank providing services")
        print("1. Balance \n 2. Withdraw \n 3. Deposit \n 4. Transfer \n 5. Ministatement \n 6.Logout")
        choice = int(input("Enter your choice(1-6):"))

        if choice ==1:
            # call balance function
            current_balance = balance(account=account)
            print("current balance is :{current_balance}")
        
        elif choice == 2:
            amount = int(input("Enter your withdraw amount:"))
            # call withdraw function
            res = withdraw(account=account,withdraw_amount=amount)
            print(yes)
            




