# Brian Williams
# Paint Job Estimator Program

import math


# Function: getFloatInput
# Validates float input, ensures positive non-zero values,
# returns a valid float.

def getFloatInput(sPromptText):
    while True:
        try:
            sUserInput = input(sPromptText + ": ")

            fValue = float(sUserInput)

            if fValue <= 0:
                print("ERROR: Value must be positive and non-zero.")
                continue

            return fValue

        except:
            print("ERROR: Input must be numeric. Try again.")



# Function: getGallonsOfPaint
# Returns number of gallons (rounded up)

def getGallonsOfPaint(fSquareFeet, fFeetPerGallon):
    fGallonsNeeded = fSquareFeet / fFeetPerGallon
    return math.ceil(fGallonsNeeded)



# Function: getLaborHours

def getLaborHours(fLaborPerGallon, iTotalGallons):
    return fLaborPerGallon * iTotalGallons



# Function: getLaborCost

def getLaborCost(fLaborHours, fLaborChargePerHour):
    return fLaborHours * fLaborChargePerHour



# Function: getPaintCost

def getPaintCost(iTotalGallons, fPaintPrice):
    return iTotalGallons * fPaintPrice



# Function: getSalesTax

def getSalesTax(sState):
    sState = sState.upper()
    if sState == "CT":
        return 0.06
    elif sState == "MA":
        return 0.0625
    elif sState == "ME":
        return 0.085
    elif sState == "NH":
        return 0.0
    elif sState == "RI":
        return 0.07
    elif sState == "VT":
        return 0.06
    else:
        return 0.0



# Function: showCostEstimate
# Writes output to screen AND file

def showCostEstimate(iGallons, fLaborHours, fLaborCost, fPaintCost, fTaxRate, sLastName):
    fSubtotal = fLaborCost + fPaintCost
    fTaxAmount = fSubtotal * fTaxRate
    fTotal = fSubtotal + fTaxAmount

    print("\n----- Cost Estimate -----")
    print(f"Gallons of Paint: {iGallons}")
    print(f"Labor Hours: {fLaborHours}")
    print(f"Labor Cost: ${fLaborCost:,.2f}")
    print(f"Paint Cost: ${fPaintCost:,.2f}")
    print(f"Tax Rate: {fTaxRate}")
    print(f"Tax Amount: ${fTaxAmount:,.2f}")
    print(f"TOTAL COST: ${fTotal:,.2f}")

    sFileName = sLastName + "_PaintJobOutput.txt"

    with open(sFileName, "w") as outfile:
        outfile.write("----- Cost Estimate -----\n")
        outfile.write(f"Gallons of Paint: {iGallons}\n")
        outfile.write(f"Labor Hours: {fLaborHours}\n")
        outfile.write(f"Labor Cost: ${fLaborCost:,.2f}\n")
        outfile.write(f"Paint Cost: ${fPaintCost:,.2f}\n")
        outfile.write(f"Tax Rate: {fTaxRate}\n")
        outfile.write(f"Tax Amount: ${fTaxAmount:,.2f}\n")
        outfile.write(f"TOTAL COST: ${fTotal:,.2f}\n")

    print(f"\nOutput file created: {sFileName}")


# MAIN PROGRAM LOGIC

def main():
    fSquareFeet = getFloatInput("Enter Square Feet of Wall")
    fPaintPrice = getFloatInput("Enter Paint Price")
    fFeetPerGallon = getFloatInput("Enter Feet per Gallon of Paint")
    fLaborPerGallon = getFloatInput("Enter Labor Hours per Gallon")
    fLaborCharge = getFloatInput("Enter Painting Labor Charge per Hour")

    sState = input("Enter state where job takes place: ")
    sLastName = input("Enter customer's last name: ")

    iGallons = getGallonsOfPaint(fSquareFeet, fFeetPerGallon)
    fLaborHours = getLaborHours(fLaborPerGallon, iGallons)
    fLaborCost = getLaborCost(fLaborHours, fLaborCharge)
    fPaintCost = getPaintCost(iGallons, fPaintPrice)
    fTaxRate = getSalesTax(sState)

    showCostEstimate(iGallons, fLaborHours, fLaborCost, fPaintCost, fTaxRate, sLastName)


# Run Program

main()
