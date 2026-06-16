#Q1-Accept two numbers and print the greatest between them.
# num1 = int(input("enter a number: "))
# num2 = int(input("enter another number: "))

# if num1 > num2:
#     print(f"{num1} is greater then {num2}")
# else:
#     print(f"{num2} is greater then {num1}")

#Q2-Accept the gender from the user as char and print the respective greeting message
# gen = input("enter gender as M or F: ")

# if gen == "M" or gen == "m":
#     print("hello sir, how are you ")
# elif gen == "F" or gen == "f":
#     print("hello maam, how are you ")
# else:
#     print("undefinde gender")

# Q3. Accept an integer and check whether it is an even number or odd.
# num = int(input("enter a number: "))

# if num%2 == 0:
#     print(f"{num} is even ")
# else:
#     print(f"{num} is odd ")

#Q4. Accept name and age from the user. Check if the user is a valid voter or not.

# name = input("enter your name: ")
# age = int(input("enter your age: "))

# if age >= 18:
#     print(f"hello {name}, you are valid voter ")
# else:
#     print("not aplicable for vote")

#Q5. Accept a year and check if it a leap year or not
# year = int(input("enter a year: "))

# if year%100 and year%400 == 0:
#     print(f"{year} is a leap year ")
# elif year%100 and year%4 == 0:
#     print(f"{year} is a leap year")
# else:
#     print("normal year")

#take the input of temperature in celsiusX
# @ Below 0°C → "Freezing Cold b
# @ 0°C to 10°C → "Very Cold b
# @ 10°C to 20°C → "Cold b
# @ 20°C to 30°C → "Pleasant b
# @ 30°C to 40°C → "Hot b
# @ Above 40°C → "Very Hot "

temp = int(input("enter the temperature in celsius: "))

if temp < 0:
    print("Freezing point")
elif temp >= 0 and temp < 10:
    print("very cold")
elif temp >= 10 and temp <= 20:
    print("cold")
elif temp >= 20 and temp <= 30:
    print("pleasant")
elif temp >= 30 and temp <= 40:
    print("hot")
else:
    print("very hot ")
