class Atm:
    def __init__(self):  # constructor
        self.pin = ""
        self.balance = 0
        self.run()

    def run(self):
        while True:
            user_input = input("""
                    Hello, how would you like to proceed:
                    1. Enter 1 to create pin
                    2. Enter 2 to deposit
                    3. Enter 3 to withdraw
                    4. Enter 4 to check balance
                    5. Enter 5 to exit
""")
            if user_input == "1":
                self.create_pin()
            elif user_input == "2":
                self.deposit()
            elif user_input == "3":
                self.withdraw()
            elif user_input == "4":
                self.check_balance()
            elif user_input == "5":
                print("Bye! Thank you for using our ATM 😊")
                break   # exits the while loop
            else:
                print("Invalid choice! Please try again.")

    def create_pin(self):
        self.pin = input("Enter your pin: ")
        print("Pin set successfully ✅")

    def deposit(self):
        temp = input("Enter your pin: ")
        if temp == self.pin:
            depo = int(input("Enter amount you want to deposit: "))
            self.balance += depo
            print("Amount deposited successfully ✅")
        else:
            print("Invalid Pin ❌")

    def withdraw(self):
        temp = input("Enter your pin: ")
        if temp == self.pin:
            withd = int(input("Enter amount you want to withdraw: "))
            if self.balance >= withd:
                self.balance -= withd
                print("Amount withdrawn successfully ✅")
            else:
                print("Insufficient funds ❌")
        else:
            print("Invalid Pin ❌")

    def check_balance(self):
        temp = input("Enter your pin: ")
        if temp == self.pin:
            print("Your Balance is:", self.balance)
        else:
            print("Invalid Pin ❌")

        
