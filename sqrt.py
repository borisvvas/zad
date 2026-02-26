
import math

def sqrt_program():
    try:
        raw = input("Enter positive integer: ")
        x = int(raw)
        if x < 0:
            print("Invalid Number")
        else:
            print(math.sqrt(x))
    except Exception:
        print("Invalid Number")
    finally:
        print("Good Bye")
