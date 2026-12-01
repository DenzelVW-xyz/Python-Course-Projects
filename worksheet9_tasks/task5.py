filename = "StudentCity.txt"


def studentFileWrite(userName, userCity):
    with open(filename, "a") as file:
        file.write(f"{userName} - {userCity}\n")


def studentFileRead():
    with open(filename, "r") as file:
        text = file.readlines()
        for line in text:
            print(line)


name = input("Enter your name: ")
city = input("Enter your city: ")

studentFileWrite(name, city)
studentFileRead()
