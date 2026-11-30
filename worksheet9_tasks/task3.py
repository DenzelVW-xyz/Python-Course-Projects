lstNumbers = []

for i in range(1, 6):
    correct_type = False
    while correct_type != True:
        try:
            number = int(input(f"Input #{i}: ").strip())
        except ValueError:
            print("Please input numbers only!")
            continue
        correct_type = True
    lstNumbers.append(number)

print(lstNumbers)
