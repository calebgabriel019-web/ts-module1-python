def main():
    print("This program calculate the tip from a meal cost")
    tip_calculator()

def tip_calculator():
    dollars_to_float = input("Enter the meal cost in dollars: ")
    percent_to_float = input("Enter the tip percentage you want to give: ")
    try:
        if not dollars_to_float or not percent_to_float:
            print("You did not enter any value. Please try again.")
            return None
        elif float(dollars_to_float) < 0 or float(percent_to_float) < 0:
            print("You entered a negative value. Please try again.")
            return None
        else:
            leave = float(dollars_to_float) * (float(percent_to_float) / 100)
            print(f" You are to Leave ${leave:.2f}as a tip for the meal cost of ${float(dollars_to_float):.2f} at {percent_to_float}%")
    except ValueError:
        print("You did not enter a valid number. Please try again.")
        return None

main()        