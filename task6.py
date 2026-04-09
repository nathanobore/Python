# A program that takes a username as input and prints it three times.
username = input("Enter your name: ")
for i in range(3):
    print(username)

# A program that takes a username and a number as input and prints the username the specified number of times.
Name=input("Enter your name: ")
Number=int(input("Enter a number: "))
for i in range(Number):
    print(Name)

#Display each letter of name on a separate line.
Name= input("Enter your name")
for letter in Name: 
    print(letter)

#use loop to ask for number below 50 and count down from 50 to that number.
while True:
    number = int(input("Enter a number below 50: "))
    if number < 50:
        break
    print("Please enter a number below 50.")
for i in range(50, number - 1, -1):
    print(i)