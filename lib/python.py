# python

#python introduction
# print("I like coding")
# print("It's really good!")

#1.Variables = a container for a value(string, integer, float, boolen)

#strings
# first_name = "Griffins"
# second_name = "Beatrice"
# food = "pizza"
# email = "Griffins123@fake.com"

#intergers
# age = 24
# quantity = 3
# num_of_students = 38

#float(contain decimal)
# price = 10.99
# distance = 5.5

#boolean(either true or false)
# is_student = True
# is_Teacher = False

#2.Typecasting = the process of converting a variable from one data type to another str(), int(), float(), bool()

# name = "Griffins Shem"
# age = 24
# gpa = 3.2
# is_student = True

# print(type(name))
# print(type(age))
# print(type(gpa))
# print(type(is_student))

#3.input() = A function that prompts the user to enter data and returns the entered data as a string

# name = input("What is your name?: ")
# age = int(input("How old are you?: "))
# age = age + 1
# print(f"Hello {name}!")
# print("HAPPY BIRTHDAY!")
# print(f"You are {age} years old.")

#exercise shopping cart program

# item = input("What item would you like to buy?: ")
# price = float(input("What is the price?: "))
# quantity = int(input("How many would you like?: "))
# total = price * quantity

# print(f"You have bought {quantity} x {item}/s")
# print(f"Your total is: ${total}")

#madlibs game
#word game where you create a story
#by filling in blanks with random words

# adjective1 = input("Enter an adjective (description): ")
# noun1 = input("Enter a noun (person, place, thing): ")
# adjective2 = input("Enter an adjective (description): ")
# verb1 = input("Enter a verb ending with 'ing'")
# adjective3 = input("Enter an adjective (description): ")

# print(f"Today i went to a {adjective1} zoo.")
# print(f"In an exhibit, I saw a {noun1}")
# print(f"{noun1} was {adjective2} and {verb1}")
# print(f"i was {adjective3}!")

#4.arithmetic & math operators

#basic arithmetic operators
# friends = 5
# friends = friends + 1
# friends += 1
# friends = friends - 2
# friends -= 2
# friends = friends * 3
# friends *= 3
# friends = friends / 2
# friends /= 2
# friends = friends ** 2
# friends **= 2
#modulus(%) => remainder most commonly used to taste even or odd numbers

# print(friends)

#built in math related functions
# x = 3.14
# y = 4
# z = 5

# result = round(x) => 3
# result = abs(y) => 4 the absolute value of a number is its    distance from zero,regardless of direction
# result = pow(4, 3) # 4*4*4 => 64
# result = max(x, y, z) => 5 (maximum value)
# result = min(x, y, z) => 3.14 (minimum value)

# print(result)

#5.if statement = Do some code only IF some condition is True, Else do something else

# age = int(input("Enter your age: "))

# if age >= 100:
#     print("You are too old to sign up")
# elif age >= 18:
#     print("You are now signed up!")
# elif age < 0:
#     print("You haven't been born yet!")
# else:
#     print("You must be 18+ to sign up")

# response = input("Would you like food? (Y/N): ")

# if response == "Y":
#     print("Have some food!")
# else:
#     print("No food for you!")

#use of boolean in if statement

# for_sale = True
# if for_sale:
#     print("This item is for sale") => will run
# else:
#     print("This item is NOT for sale")

# online = False
# if online:
#     print("The user is online")
# else:
#     print("The user is offline") => will run

#6.python calculator program(exercise)

# operator = input("Enter an operator (+ - * /): ")
# num1 = float(input("Enter the 1st number: "))
# num2 = float(input("Enter the 2nd number: "))

# if operator == "+":
#     result = num1 + num2
#     print(round(result, 3))
# elif operator == "-":
#     result = num1 - num2
#     print(round(result, 3))
# elif operator == "*":
#     result = num1 * num2
#     print(round(result, 3))
# elif operator == "/":
#     result = num1 / num2
#     print(round(result, 3))
# else:
#     print(f"{operator} is not valid operator")

#7.Python weight converter program
# weight = float(input("Enter your weight: "))
# unit = input("Kilograms or Pounds? (K or L):  ")

# if unit == "K":
#     weight = weight * 2.205
#     unit = "Lbs."
#     print(f"Your weight is: {round(weight, 1)} {unit}")
# elif unit == "L":
#     weight = weight / 2.205
#     unit = "Kgs."
#     print(f"Your weight is: {round(weight, 1)} {unit}")
# else:
#     print(f"{unit} was not valid")

#8.LOGICAL OPERATORS = evaluate multiple conditions(or , and, not)
#                   or = at least one condition must be True
#                   and = both conditions must be True
#                   not = inverts the condition(not false, not true)

#or example
# temp = 25
# is_raining = False

# if temp > 35 or temp < 0 or is_raining:
#     print("The outdoor event is cancelled")
# else:
#     print("The outdoor event is still scheduled")

#and example(both should be true for the statement to be true)
# temp = 25
# is_sunny = True
# if temp >= 28 and is_sunny:
#     print("It is HOT outside")
#     print("It is SUNNY")
# elif temp <= 0 and is_sunny:
#     print("It is COLD outside")
#     print("It is SUNNY")
# elif 28 > temp > 0 and is_sunny:
#     print("It is WARM outside")
#     print("It is SUNNY")
# elif temp >= 28 and not is_sunny:
#     print("It is HOT outside")
#     print("It is CLOUDY")
# elif temp <= 0 and not is_sunny:
#     print("It is COLD outside")
#     print("It is CLOUDY")
# elif 28 > temp > 0 and not is_sunny:
#     print("It is WARM outside")
#     print("It is CLOUDY")

#9.CONDITIONAL EXPRESSION = a one line shortcut for the if else statement(ternary operator)

# num = 5
# num1 = -5
# print("Positive" if num > 0 else "Negative") = positive
# print("Positive" if num1 > 0 else "Negative") = negative

# num = 6
# result = "EVEN" if num % 2 == 0 else "ODD"
# print(result) = EVEN

#10.OBJECT oRIENTED PROGRAMMING = a programming paradigm that uses objects and classes to structure code

# writing a class
class Backpack: #class name and should be capitalized
    def __init__(self, color, size): #initializer method that runs when an object is created
        self.items = []
        self.color = color
        self.size = size


my_backpack = Backpack("blue", "medium") #creating an object of the Backpack class
print(my_backpack)  # Output: <__main__.Backpack object at 0x...>
print(my_backpack.color)  # Output: blue
print(my_backpack.size)   # Output: medium
print(my_backpack.items)  # Output: []