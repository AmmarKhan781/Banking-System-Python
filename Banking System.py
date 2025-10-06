def show(balance):
    print(f"Your Current Balance is: {balance:.2f}")
def deposit():
    dep = float(input("Enter the Amount of Money to Deposit: "))
    if dep <=0:
        print("Enter Amount Greater than 0!")
        return 0
    else:
        return dep
def withdraw(balance):
    withdra = float(input("Enter the Amount of Money to Withdraw: "))
    if withdra <0:
        print("Enter Amount Greater than 0!")
        return 0
    elif withdra > balance:
        print("Insufficient Funds!")
        return 0
    else:
        return withdra
def main():
    balance = 0

    while 1:
        print("-------- Welcome to Gareebo Bank --------")
        print("*****************************************")
        print("1. Show Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")
        print("*****************************************")
        choice = input("Enter your choice: ")
        print("_________________________________________\n")
        match choice:
            case '1':
                show(balance)
                print("_________________________________________")
            case '2':
                balance += deposit()
                print("_________________________________________")

            case '3':
                balance -= withdraw(balance)
                print("_________________________________________")
            case '4':
                break
            case '_':
                print("Invalid Input!")
                print("_________________________________________")
    print("Thank You for Visiting😊")
    print("_________________________________________")

if __name__ == '__main__':
    main()