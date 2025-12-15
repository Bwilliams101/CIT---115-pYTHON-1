# Get pricipal investment:amount to be invested
principal_investment = float(input('Enter the starting principal: '))


# Get intrest rate
ir = float(input('Enter annual interest rate: '))


# Get how many times a year the interest is compounded
m = int(input('How many times per year is the interest compounded? '))



# Get how many years the account earns interest

number_periods = float(input('For how many years will the account earn interest? '))

# Convert annual interest rate from percent to decimal
r = ir / 100


# Compute the Future Value using the compound interest formula
Future_Value = principal_investment * (1 + (r / m)) ** (m * number_periods)

# Display the result formatted with a dollar sign and 2 decimal places
print(f"Future_Value: ${Future_Value:,.2f}")




