MERCURY = 0.38
VENUS = 0.91
MOON = 0.165
MARS = 0.38
JUPITER = 2.34
SATURN = 0.93
URANUS = 0.92
NEPTUNE = 1.12
PLUTO = 0.066

# Get user's name and weight
sName = input('What is your name? ')
Earth_weight = float(input('What is your weight? '))

# Display user's name and here are your weights on planets
print(sName, 'here are your weights on our Solar System\'s planets')

# Calculate the weight on each planet. Earth's weight times planet surface gravity factor
f_weight = Earth_weight*MERCURY
f_weight1 = Earth_weight*VENUS
f_weight2 = Earth_weight*MOON
f_weight3 = Earth_weight*MARS
f_weight4 = Earth_weight*JUPITER
f_weight5 = Earth_weight*SATURN
f_weight6 = Earth_weight*URANUS
f_weight7 = Earth_weight*NEPTUNE
f_weight8 = Earth_weight*PLUTO

# Display weight on each planet and put in column
print(f'Weight on Mercury:{f_weight:>10,.2f}')
print(f'Weight on Venus:{f_weight1:>12,.2f}')
print(f'Weight on Moon:{f_weight2:>13,.2f}')
print(f'Weight on Mars:{f_weight3:>13,.2f}')
print(f'Weight on Jupiter:{f_weight4:>10,.2f}')
print(f'Weight on Saturn:{f_weight5:>11,.2f}')
print(f'Weight on Uranus:{f_weight6:>11,.2f}')
print(f'Weight on Neptune:{f_weight7:>10,.2f}')
print(f'Weight on Pluto:{f_weight8:>12,.2f}')
