name=str(input("ENTER YOUR NAME"))
print("YOU ARE WELL COME",name)
# BANK USSD SYSTEM
# function + while loop + nested if statement
def bank_ussd(): bal
def bank_ussd():
    balance = 100000
    pin = "1234"
    entered_pin = input("Enter your PIN: ")
    if entered_pin == pin:
        while True:
            print("PLEASE",name,"HAVE YOUR CHOICE")
            print("1. Check Balance")
            print("2. Deposit")
            print("3. Withdraw")
            print("4. Exit")
            choice = input("Select an option: ")  #choice
            if choice == "1": # check bal
                print("Your balance is ₦",balance)
            elif choice == "2": # dep bal
                amount = float(input("Enter amount to deposit: "))
                balance += amount
                print("Deposit successful. New balance: ₦",balance)
            elif choice == "3": # witd bal
                amount = float(input("Enter amount to withdraw: "))
                if amount <= balance:      
                    balance -= amount
                    print("Withdrawal successful. New balance: ₦",balance)
                else:
                    print("Insufficient funds")
            elif choice == "4": # exit
                print("Thank you for banking with us.")
                break
            else:
                print("Invalid option")
    else:
        print("Incorrect PIN")
bank_ussd()