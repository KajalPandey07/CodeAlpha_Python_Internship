
stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 150,
}

stocks_name = input("enter Stock Name :").upper()
quantity = int(input("enter Quantity:"))

if stock_name in stocks:
    total = stocks[ stock_name] * quantity
    print("Total Investment = ",total)

else:
    print("Stock Not Found")