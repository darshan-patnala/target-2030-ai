# Implementation of a Basic Student Percentage Calculator
sub1 = str(input("Enter the name of subject 1: "))          #Taking Input of subject names
sub2 = str(input("Enter the name of subject 2: "))
sub3 = str(input("Enter the name of subject 3: "))
sub4 = str(input("Enter the name of subject 4: "))

marks1 = int(input(f"Enter the marks obtained in {sub1}: "))        #Taking input of marks
marks2 = int(input(f"Enter the marks obtained in {sub2}: "))
marks3 = int(input(f"Enter the marks obtained in {sub3}: "))
marks4 = int(input(f"Enter the marks obtained in {sub4}: "))

total_marks = marks1 + marks2 + marks3 + marks4         #Calculating total marks
percentage = (total_marks / 400) * 100                  #Calculating percentage
print(f"Total marks obtained are: {total_marks}")
print(f"Percentage obtained is: {percentage:.2f}%")     #Displays upto 2 decimal points