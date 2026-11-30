filename = "StudentCity.txt"


def studentFileWrite(userName, userCity):
    with open(filename, "a") as file:
        file.write(f"{userName} - {userCity}")


name = input("Enter your name: ")
city = input("Enter your city: ")

studentFileWrite(name, city)
