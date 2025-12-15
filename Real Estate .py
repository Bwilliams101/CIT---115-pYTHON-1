# Brian Williams
# Real Estate Analyzer

#Prompt user for a property sales valu and then return a validated float
#keep promting until we get a valid float

def getFloatingInput(s_prompt):
    while True:
        #show prompt and read line from user
        #I added a space for readability


        s_user_input = input(s_prompt + " ")
        try:
            #attempt to convrt the staring to a float
            f_value = float(s_user_input)
            if f_value <= 0:
                print("Number greater than O")
                continue

            return f_value

        
        except ValueError:
            print("Input number greater than 0")


def getMedian(l_sorted_values):
    #compute median of a stored list
    #determine how many times are in list
    i_count = len(l_sorted_values)
    #defensive programming
    if i_count == 0:
        raise ValueError ("Median is undefined for empty list")
    #integer midpoint
    i_mid = i_count // 2

    if i_count % 2 == 1 :
        return float(l_sorted_values[i_mid])

    f_left_middle = l_sorted_values[i_mid - 1]
    f_right_middle = l_sorted_values[i_mid]
    f_median = (f_left_middle + f_right_middle) / 2.0
    return f_median

def get_yes_no(s_prompt):
    while True:
        s_answer = input(s_prompt + " ").strip()

        if s_answer in ("Y" , "y"):
            return True
        elif s_answer in ("n", "N"):
            return False

def main():
    print("REAL ESTATE ANALYZER")


    #Create a list
    l_sales =[]
    #Input loop for all entries
    while True:
        f_sales_price = getFloatingInput("Enter proerty value")

        l_sales.append(f_sales_price)

        b_another = get_yes_no("Enter a value Y or N")
        if not b_another:
                break

    #Sort from smallest up         
        l_sales.sort()
    #print a header
        print(f"\n With {len(l_sales)} entries:")

    for i_index, f_value in enumerate(l_sales, start=1):
         print(f"Property {i_index} ${f_value:,.2f}")

    #Minimum values
    f_min = min(l_sales)
    #Max
    f_max = max(l_sales)
    #Sum
    f_total = sum(l_sales)
    #average
    f_average = f_total / len(l_sales)
    #Median
    f_median = getMedian(l_sales)
    #commission
    f_commission = f_total * 0.03

    #Output
    print(f"Minimun: ${f_min:,.2f}")
    print(f"Maximun: ${f_max:,.2f}")
    print(f"Total: ${f_total:,.2f}")
    print(f"Average: ${f_average:,.2f}")
    print(f"Median: ${f_median:,.2f}")
    print(f"Commission: ${f_commission:,.2f}")

if __name__ == "__main__":
    main()

