class shoppingcart:
    def __init__(self,name,price):
        self.name = name
        self.price = price
    def __add__(self,other):
        return  self.name,self.price+other.price

cart1= shoppingcart("dress",100)
cart2= shoppingcart("dress",200)
print(cart1+cart2)