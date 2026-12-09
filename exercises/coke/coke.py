def main():
    print("This program accepts payment for the cost of a drink")

def cost_calculator():
    coke_cost = 50
    print("We accepts coins of 25,10,5 dollars as payment")
    while coke_cost > 0:
        try:
            payment = int(input("Enter the amount you want to pay:$ "))
            if payment not in [25, 10, 5]:
                print("Error :enter a valid number")
                continue
            elif payment in [25,10,5]:
                coke_cost -= payment
        except ValueError:
            continue
    amount_due = abs(coke_cost)
    print(f"Amount due:{amount_due}")



cost_calculator()