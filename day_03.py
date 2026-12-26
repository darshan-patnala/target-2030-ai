#Finding the largest number among the given three numbers
num1 = int(input("Enter the First Number: "))
num2 = int(input("Enter the Second Number: "))          #This takes the input from the user
num3 = int(input("Enter the Third Number: "))

if num1 > num2 and num1 > num3:
    print(f"{num1} is the Largest number.")             #These are the conditions to check whether the number is largest or not
elif num2 > num1 and num2 > num3:
    print(f"{num2} is the Largest number.")
else:
    print(f"{num3} is the Largest number.")