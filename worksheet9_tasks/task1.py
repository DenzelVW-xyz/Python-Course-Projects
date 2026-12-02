a = 56
b = 99

print(a / b)
b = 0
try:
    a / b
except ZeroDivisionError as e:
    print("You encountered the following error:", e)
    print("You may not divide by zero.")
