
def ATM_Simulator():
    balance = 5000000
    PIN = "908844"

    User_pin = input("Enter your PIN: ")

    if(User_pin == PIN):
        Amount = int(input("Enter amount to withdraw: "))
        if(Amount <= balance):
            balance -= Amount
            print("Please collect your cash: ", Amount)
            print("Reamainig balance: ", balance)
        else:
            print("Insufficiant balence.")
    else:
        print("Wrong PIN")

ATM_Simulator()                    