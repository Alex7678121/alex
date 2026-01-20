amount=float(input("enter the number: ")) 
sell_amount=float(input("enter the sell amount: "))


if sell_amount>amount:
          print("profit =",sell_amount-amount)
else:
        print("loss =",amount-sell_amount)
