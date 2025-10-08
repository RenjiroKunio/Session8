class bankAccount:
    bank_name = "BCA"

    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def currentBalance(self):
        print(f"Your Current Balance in {self.bank_name} is {self.balance}")

    def deposit(self, depo):
        self.balance += depo
        print(f"You have deposited: {depo}")
        print(f"Your current balance is {self.balance}")

    def withdraw(self, withdraw):
        val = self.balance - withdraw
        if val < 0:
            print("Insufficient Funds")
        else:
            print(f"Your current balance is: ")
YourTurn = bankAccount("Renji", 0)

someoneelseTurn = bankAccount("Billy", 500)

YourTurn.currentBalance()
YourTurn.deposit(800)
YourTurn.withdraw(550)

someoneelseTurn.currentBalance()
someoneelseTurn.deposit(200)
someoneelseTurn.withdraw(900)