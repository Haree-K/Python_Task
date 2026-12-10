class bank:
    def __init__(self,total):
        self.balance=total

    def deposit( self,deposit  ):
        self.balance= self.balance + deposit
        # print(self.balance)
    def withdraw(self,withdraw):
        self.balance = self.balance - withdraw
        # print(self.balance)
        self.balance = self.balance
    def check_balance(self):
        print(self.balance)


total=int(input("Enter the total balance:"))
iob=bank(total)
withdraw=int(input("enter withdraw amount:"))
iob.withdraw(withdraw)
iob.check_balance()
deposit=int(input("enter deposit amount:"))
iob.check_balance()
iob.deposit(deposit)
iob.check_balance()




