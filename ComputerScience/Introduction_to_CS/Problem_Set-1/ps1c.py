initial_deposit = float(input("Enter the initial deposit: "))
home_cost = 800000
down_payment = home_cost * 0.25
months = 36

low = 0.0
high = 1.0
steps = 0
amount_saved = 0.0

while abs(amount_saved - down_payment) > 100:
    r = (low + high) / 2
    amount_saved = initial_deposit * ((1 + r / 12) ** months)
    steps += 1

    if amount_saved < down_payment - 100:
        low = r
    elif amount_saved > down_payment + 100:
        high = r
    else:
        break

print("Best savings rate:", round(r, 4))
print("Steps in bisection search:", steps)
