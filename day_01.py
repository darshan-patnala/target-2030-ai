#This is a simple Python program example that shows the implementation of Variables, Integers, and Strings
#Variables
my_age = 17                     #created a name to the data "17"
print("I was ", my_age)

my_age = 18                     #assigned the same name to a new data "18"
print("I am ", my_age)

#Integers
a = int(input("Enter an integer: "))           #Takes input from user for first variable "a"
b = int(input("Enter another integer: "))      #Takes input from user for second variable "b"
print("Sum: ", a + b)                            #Prints the sum of the two integers

#Another example
print(a / b)        #This displays a decimal for some
print(a // b)      #This displays the whole number for all

#Strings
greet = "Hello"             #Variable name "greet" for text "Hello"
print(greet)                #Prints "Hello"

greet = "Hi"            #Strings cannot changed once declared, but can assign a new string
print(greet)               #Prints "Hi"

#using f-string
age = int(input("Enter your age: "))         #Takes input from user for variable "age"
print(f"You are {age} years old")         #Prints the age using f-string
                                        #It is lot easier and faster to code using f-string
#Another example
c = 6
d = "6" 
print(c + c)         #This will print "12" because c is an integer
print(d + d)        #This will print "66" because d is a string