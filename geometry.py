import sys
def read_float(prompt):
    while True:
        try:
            value = float(input(prompt))
            return value
        except ValueError:
            print("Invalid number. Try again.")

def triangle_area():
    a = read_float("Enter side a: ")
    h = read_float("Enter height h: ")
    return a * h / 2

def square_area():
    a = read_float("Enter side a: ")
    return a * a

def rectangle_area():
    a = read_float("Enter side a: ")
    b = read_float("Enter side b: ")
    return a * b

def rhombus_area():
    a = read_float("Enter side a: ")
    h = read_float("Enter height h: ")
    return a * h

def trapezoid_area():
    a = read_float("Enter base a: ")
    b = read_float("Enter base b: ")
    h = read_float("Enter height h: ")
    return (a + b) * h / 2

def main():
    menu = """
Choose figure:
1. Triangle
2. Square
3. Rectangle
4. Rhombus
5. Trapezoid
0. Exit
"""
    while True:
        print(menu)
        choice = input("Enter choice: ")

        if choice == "1":
            print("Triangle area:", triangle_area())
        elif choice == "2":
            print("Square area:", square_area())
        elif choice == "3":
            print("Rectangle area:", rectangle_area())
        elif choice == "4":
            print("Rhombus area:", rhombus_area())
        elif choice == "5":
            print("Trapezoid area:", trapezoid_area())
        elif choice == "0":
            print("Good bye.")
            sys.exit(0)
        else:
            print("Invalid choice.")

        print("-" * 40)

if __name__ == "__main__":
    main()
