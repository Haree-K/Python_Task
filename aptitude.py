#
# apple=int(input("enter your apple: "))
# balance= int(input("enter your balance percentage: "))
# rem=apple*(100-balance)/100
# print(rem)
#
#
#
# purcased=5200
# spent=800
# sell=5500
# loss=purcased+spent-sell
# percent=loss/100
# print(percent)


# time and work
# length=100
# speed=30*5/18
# time=length/speed
# print(time)
#
# length=125
# time=30
# speed=length/time
# print(speed*18/5)

# length=120
# time=10
# speed=length/time
# print(speed)
total_purchase = 0
total_sales = 0


for day in range(1, 8):
    print("Day", day)

    buy_qty = int(input("Enter purchase quantity: "))
    buy_price = float(input("Enter purchase price per unit: "))

    sell_qty = int(input("Enter selling quantity: "))
    sell_price = float(input("Enter selling price per unit: "))

    total_purchase = total_purchase+ buy_qty * buy_price
    total_sales = total_sales+sell_qty * sell_price

print("Total Purchase Amount:", total_purchase)
print("Total Sales Amount:", total_sales)

if total_sales > total_purchase:
    profit = total_sales - total_purchase
    percentage = (profit / total_purchase) * 100

    print("Profit Amount:", profit)
    print("Profit Percentage:", percentage, "%")

elif total_purchase > total_sales:
    loss = total_purchase - total_sales
    percentage = (loss / total_purchase) * 100

    print("Loss Amount:", loss)
    print("Loss Percentage:", percentage, "%")

else:
    print("No Profit No Loss")
