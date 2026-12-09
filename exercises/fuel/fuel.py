from fractions import Fraction
def main():
    print("This program outputs the fuel evel of a car.")
    fuel()

def fuel():
    while True:
        try:
            fuel_level = input("Enter the fuel level as a fraction (e.g ,3/4).")
            f_fuel_level = Fraction(fuel_level)
        except ValueError:
            print("Invalid input: Enter a valid number like 3/4")
            continue
        except ZeroDivisionError:
            print("the denominator cannot be zero")
            continue
        fuel_percent = f_fuel_level * 100

        if fuel_percent < 1:
            print("E")
        elif fuel_percent > 99:
            print("F")  
        else:
            print(f"{fuel_percent:.0f}%")

if __name__ == "__main__":
    main()
        