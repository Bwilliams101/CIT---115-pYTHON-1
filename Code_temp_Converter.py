# Welcome message with name
print('Welcome to Brian\'s Code Temperature Converter:')

# Prompt user for Temperature
f_temp = float(input('Enter the temperature:'))

# Prompt user if the Temp was entered Fahrenheit or Celsius
s_type = input('Is the temp F for Fahrenheit or C for Celsius?:')

# Validate input type
if s_type not in  {'f', 'c'}:
    print('Enter a F or C')

# Fahrenheit to Celsius conversion
if s_type == 'f':
    if f_temp > 212:
        print("Temp can not be > 212")
    else:
        f_Celsius = (5.0 / 9.0) * (f_temp - 32)
        print(f"The Celsius equivalent is: {f_Celsius:.1f}")   

# Celsius to Fahrenheit conversion
elif s_type == 'c':
    if f_temp > 100:
        print("Temp can not be > 100")
    else:
        f_Fahrenheit = ((9.0 / 5.0) * f_temp) + 32
        print(f"The Fahrenheit equivalent is: {f_Fahrenheit:.1f}")
