#Simple Vote Eligibility Checker

print("Welcome to Vote Eligibility Checker!!!")
age = int(input("Enter your age: "))     #This takes the input from the user

#These are conditions to check whether the entered age is eligible for voting or not and prints the result accordingly
if age >= 18:
    print("You are completely eligible to vote.")   
else:
    print("Your age does not meet the eligibility criteria to vote.")