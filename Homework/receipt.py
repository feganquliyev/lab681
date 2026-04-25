
item1 = "Bread"
price1 = 1.20
item2 = "Milk"
price2 = 2.50
item3 = "Sugar Powder"
price3 = 3.00
total = price1 + price2 + price3
print("----- RECEIPT -----")
print(f"{item1:10} {price1:>5.2f} AZN")
print(f"{item2:10} {price2:>5.2f} AZN")
print(f"{item3:10} {price3:>5.2f} AZN")
print("-------------------")
print(f"TOTAL:      {total:.2f} AZN")