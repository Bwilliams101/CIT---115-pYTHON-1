def get_numeric_input(strPrompt, blnAllowZero=False):
    while True:
        try:
            fltValue = float(input(strPrompt))

            # Validate values that cannot be zero or negative
            if not blnAllowZero:
                if fltValue <= 0:
                    print("ERROR: Value must be a positive number.")
                    continue
            else:
                if fltValue < 0:
                    print("ERROR: Value cannot be negative.")
                    continue

            return fltValue

        except ValueError:
            print("ERROR: Invalid entry. Please enter a numeric value.")


# 1. Get required user inputs with validation
fltDeposit = get_numeric_input("Enter the Deposit Amount: ")
fltInterestPercent = get_numeric_input("Enter the Annual Interest Rate (%): ")
intMonths = int(get_numeric_input("Enter the Number of Months: "))
fltGoal = get_numeric_input("Enter Savings Goal (0 allowed): ", blnAllowZero=True)

# 3. Convert interest to decimal and compute monthly interest rate
fltInterestRate = fltInterestPercent / 100          # convert % to decimal
fltMonthlyRate = fltInterestRate / 12               # convert to monthly

# Store original deposit for later goal calculation
fltOriginalDeposit = fltDeposit

print("\n===== MONTHLY ACCOUNT BALANCE =====")

# 4. Loop to compound interest each month and display output
for intMonth in range(1, intMonths + 1):
    # Interest earned this month
    fltInterestEarned = fltDeposit * fltMonthlyRate
    
    # New deposit balance
    fltDeposit += fltInterestEarned

    # Display formatted currency output
    print(f"Month {intMonth}: ${fltDeposit:,.2f}")


# 5. Loop to determine how long it takes to reach goal
if fltGoal == 0:
    print("\nNo goal amount entered. Goal prediction skipped.")
else:
    fltBalance = fltOriginalDeposit
    intGoalMonth = 0

    # Loop continues until balance reaches goal
    while fltBalance < fltGoal:
        fltBalance += fltBalance * fltMonthlyRate
        intGoalMonth += 1

    # Display results with commas for thousands place
    print("\n===== SAVINGS GOAL PREDICTION =====")
    print(f"It will take {intGoalMonth:,} months to reach at least ${fltGoal:,.2f}.")


print("\nProgram Complete.")
