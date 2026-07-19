actual_amount = float(input("please enter actual product price amount: "))
sales_amount = float(input("please enter sales amount price: "))

if sales_amount > actual_amount:
    amount = sales_amount - actual_amount
    print("profit is {0} ".format(amount))
    
else:
    print("no profit")