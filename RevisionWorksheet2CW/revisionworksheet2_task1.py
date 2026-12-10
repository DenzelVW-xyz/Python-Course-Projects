from math import pi


def get_square_or_rectangle_area(length, width):
    if length == width:
        print(f"Area of Square: {length * width}")
    else:
        print(f"Area of Rectangle: {length * width}")


def get_circle_area(radius):
    print(f"Area of Circle: {pi * (radius**2)}")


def get_triangle_area(length, width):
    print(f"Area of Triangle: {(length * width) / 2}")


while True:
    print("Menu\n1....Square\n2....Circle\n3....Rectangle\n4....Triangle\n0....Exit")
    try:
        user_choice = int(input("Enter your choice: ").strip())
    except ValueError:
        print("Please enter a number!")
        continue

    if user_choice == 1:
        try:
            length_and_width = int(
                input(
                    "Please enter the number that will be the length and width for your square: "
                ).strip()
            )
        except ValueError:
            print("Please enter a number!")
            continue
        get_square_or_rectangle_area(length_and_width, length_and_width)

    elif user_choice == 2:
        try:
            radius = int(
                input(
                    "Please enter the number that will be the radius for your circle: "
                ).strip()
            )
        except ValueError:
            print("Please enter a number!")
            continue
        get_circle_area(radius)

    elif user_choice == 3:
        try:
            length = int(input("Please enter the length of your rectangle: ").strip())
            width = int(input("Please enter the width of your rectangle: ").strip())
        except ValueError:
            print("Please enter a number!")
            continue
        get_square_or_rectangle_area(length, width)

    elif user_choice == 4:
        try:
            length = int(input("Please enter the length of your triangle: ").strip())
            width = int(input("Please enter the width of your triangle: ").strip())
        except ValueError:
            print("Please enter a number!")
            continue
        get_triangle_area(length, width)

    elif user_choice == 0:
        raise SystemExit(0)

    else:
        print("Invalid choice.")
