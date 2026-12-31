#Simple Vote Eligibility Checker

# print("Welcome to Vote Eligibility Checker!!!")
# age = int(input("Enter your age: "))     This takes the input from the user

#These are conditions to check whether the entered age is eligible for voting or not and prints the result accordingly
# if age >= 18:
#     print("You are completely eligible to vote.")   
# else:
#     print("Your age does not meet the eligibility criteria to vote.")

#Simple New Year greeter
name = input("Enter your name: ")
date = input("Enter today's date (DD-MM): ")

if date == "01-01":
    print(f"Hi {name}, Wishing you a very Happy New Year!!!")
    print("May this year be what you want it to be, and may all your dreams come true.")
elif date == "31-12":
    print(f"Hi {name}, Advance Happy New Year!!")
    print("I hope you've had a wonderful time and are looking forward to the new year ahead.")
else:
    print(f"Hi {name}. Have a Great Day!")