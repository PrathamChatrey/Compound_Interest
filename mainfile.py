# Function to calculate compound interest yearly
def yearly(p, r, t):
    amount = p * (1 + r / 100) ** t
    ci = amount - p
    print("Yearly Compound Interest:", round(ci, 2))


# Function to calculate compound interest half-yearly
def half_yearly(p, r, t):
    amount = p * (1 + r / 200) ** (2 * t)
    ci = amount - p
    print("Half-Yearly Compound Interest:", round(ci, 2))


# Function to calculate compound interest quarterly
def quarterly(p, r, t):
    amount = p * (1 + r / 400) ** (4 * t)
    ci = amount - p
    print("Quarterly Compound Interest:", round(ci, 2))


# Main program
p = float(input("Enter Principal Amount: "))
r = float(input("Enter Rate of Interest: "))
t = float(input("Enter Time in Years: "))

yearly(p, r, t)
half_yearly(p, r, t)
quarterly(p, r, t)
