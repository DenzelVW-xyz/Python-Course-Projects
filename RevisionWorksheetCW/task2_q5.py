laptop_price_1 = float(input("What is the price of the first laptop?: "))
laptop_price_2 = float(input("What is the price of the second laptop?: "))
total = laptop_price_1 + laptop_price_2

if total > 1000:
    total -= total * 0.05

print(f"€ {round(total, 2)}\nCashier Name: Jimmy")
