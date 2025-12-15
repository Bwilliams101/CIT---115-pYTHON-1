# Grade Analyzer Program
# This program calculates the average of 4 test scores, drops the lowest score, 
# and assigns a letter grade based on the average.

# Prompt for the person's name
strName = input("Enter the person's name: ")

# Prompt for 4 test scores, only whole numbers
try:
    intTest1 = int(input("Enter Test 1 score: "))
    intTest2 = int(input("Enter Test 2 score: "))
    intTest3 = int(input("Enter Test 3 score: "))
    intTest4 = int(input("Enter Test 4 score: "))
except ValueError:
    print("Please enter whole numbers only.")
    raise SystemExit

# Check for negative scores
if intTest1 < 0 or intTest2 < 0 or intTest3 < 0 or intTest4 < 0:
    print("Test scores must be greater than 0.")
    raise SystemExit

# Ask if the lowest grade should be dropped
strDropLowest = input("Drop the lowest grade? (Y/N): ").upper()

# Validate Drop Lowest input
if strDropLowest != "Y" and strDropLowest != "N":
    print("Enter Y or N to Drop the Lowest Grade.")
    raise SystemExit

# Calculate average
if strDropLowest == "Y":
    # Determine the lowest score without using min() or lists
    if intTest1 <= intTest2 and intTest1 <= intTest3 and intTest1 <= intTest4:
        fltAverage = (intTest2 + intTest3 + intTest4) / 3.0
    elif intTest2 <= intTest1 and intTest2 <= intTest3 and intTest2 <= intTest4:
        fltAverage = (intTest1 + intTest3 + intTest4) / 3.0
    elif intTest3 <= intTest1 and intTest3 <= intTest2 and intTest3 <= intTest4:
        fltAverage = (intTest1 + intTest2 + intTest4) / 3.0
    else:
        fltAverage = (intTest1 + intTest2 + intTest3) / 3.0
else:
    fltAverage = (intTest1 + intTest2 + intTest3 + intTest4) / 4.0

# Determine letter grade
if fltAverage >= 97.0:
    strGrade = "A+"
elif fltAverage >= 94.0:
    strGrade = "A"
elif fltAverage >= 90.0:
    strGrade = "A-"
elif fltAverage >= 87.0:
    strGrade = "B+"
elif fltAverage >= 84.0:
    strGrade = "B"
elif fltAverage >= 80.0:
    strGrade = "B-"
elif fltAverage >= 77.0:
    strGrade = "C+"
elif fltAverage >= 74.0:
    strGrade = "C"
elif fltAverage >= 70.0:
    strGrade = "C-"
elif fltAverage >= 67.0:
    strGrade = "D+"
elif fltAverage >= 64.0:
    strGrade = "D"
elif fltAverage >= 60.0:
    strGrade = "D-"
else:
    strGrade = "F"

# Output results formatted to 1 decimal place
print(f"\nName: {strName}")
print(f"Average: {fltAverage:.1f}")
print(f"Letter Grade: {strGrade}")
