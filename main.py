cost_price = int(input("Enter the cost price: "))
selling_price = int(input("Enter the selling price: "))
if selling_price > cost_price:
    print("There has been a profit")
elif selling_price == cost_price:
    print("There is no profit or loss")
else:
    print("There has been a loss")