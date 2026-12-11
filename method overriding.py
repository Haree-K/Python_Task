class ATM:
    def transaction(self):
        print("ATM transaction")

class UPI(ATM):
    def transaction(self):
        print("UPI transaction")

class CARD(ATM):
    def transaction(self):
        print("CARD transaction")

card=ATM()
card.transaction()