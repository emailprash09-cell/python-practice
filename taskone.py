# 1. Write a program to check whether the given number is in between 1 and 100 or not.

num = int(input("Enter a number: "))

if 1 <= num <= 100:
    print("The number is between 1 and 100.")
else:
    print("The number is NOT between 1 and 100.")

# 2. Check whether the user input number is even or odd and display it to user. 

num = int(input("Enter a number: "))

if num % 2 == 0:
    print("The number is EVEN.")
else:
    print("The number is ODD.")

#   3. Write a program that asks the user for a number in the range of 1 to 12. The program should display the corresponding month, where 1=january, 2=february,3=march,4=april,5=may,6=june,7=july, 8=august,9=september,10=october,11=november,12=december. The program should display an error message if the user enters a number that is outside the range of 1 to 12. 
num = int(input("Enter a number (1-12): "))

if num == 1:
    print("January")
elif num == 2:
    print("February")
elif num == 3:
    print("March")
elif num == 4:
    print("April")
elif num == 5:
    print("May")
elif num == 6:
    print("June")
elif num == 7:
    print("July")
elif num == 8:
    print("August")
elif num == 9:
    print("September")
elif num == 10:
    print("October")
elif num == 11:
    print("November")
elif num == 12:
    print("December")
else:
    print("Error: Number must be between 1 and 12.")

#  4. A school has following rules for grading system: a. Below 25 - F b. 25 to 45 - E c. 45 to 50 - D d. 50 to 60 - C e. 60 to 80 - B f. Above 80 - A Ask user to enter marks and print the corresponding grade.          
marks = float(input("Enter your marks: "))

if marks < 25:
    print("Grade: F")
elif 25 <= marks < 45:
    print("Grade: E")
elif 45 <= marks < 50:
    print("Grade: D")
elif 50 <= marks < 60:
    print("Grade: C")
elif 60 <= marks < 80:
    print("Grade: B")
elif marks >= 80:
    print("Grade: A")
else:
    print("Invalid input")

#5. Write a program to check whether a number is divisible by 7 or not  
num = int(input("Enter a number: "))

if num % 7 == 0:
    print("The number is divisible by 7.")
else:
    print("The number is NOT divisible by 7.")

#6. 
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
op = input("Enter operator (+, -, *, /): ")

if op == '+':
    print("Your Answer is:", a + b)
elif op == '-':
    print("Your Answer is:", a - b)
elif op == '*':
    print("Your Answer is:", a * b)
elif op == '/':
    if b != 0:
        print("Your Answer is:", a / b)
    else:
        print("Error: Division by zero")
else:
    print("Invalid operator")

#7.
salary = float(input("Enter salary: "))
credit = int(input("Enter credit score: "))

if salary >= 50000 and credit >= 700:
    print("Eligible")
else:
    print("Not Eligible")

#8.               
n = int(input("Enter a number: "))

if n % 3 == 0 and n % 5 == 0:
    print("FizzBuzz")
elif n % 5 == 0:
    print("Buzz")
elif n % 3 == 0:
    print("Fizz")
else:
    print(n)

#9. 
marks = int(input("Enter marks: "))

if 90 <= marks <= 100:
    print("Grade A")
elif 80 <= marks <= 89:
    print("Grade B")
elif 70 <= marks <= 79:
    print("Grade C")
else:
    print("Fail")

#10.
marks = int(input("Enter marks: "))

if 90 <= marks <= 100:
    print("Grade A")
elif 80 <= marks <= 89:
    print("Grade B")
elif 70 <= marks <= 79:
    print("Grade C")
else:
    print("Fail")

#11.
age = int(input("Enter age: "))

if age < 13:
    print("Child")
elif 13 <= age <= 19:
    print("Teenager")
else:
    print("Adult")

#12. 
ch = input("Enter a character: ")

if ch.isupper():
    print("Uppercase")
elif ch.islower():
    print("Lowercase")
elif ch.isdigit():
    print("Digit")
else:
    print("Special character")              

#13.    
color = input("Enter color (Red, Yellow, Green): ").lower()

if color == "red":
    print("Stop")
elif color == "yellow":
    print("Get Ready")
elif color == "green":
    print("Go")
else:
    print("Invalid color")

#14.
age = int(input("Enter age: "))
exp = int(input("Enter experience (years): "))

if age > 18 and exp >= 2:
    print("Eligible")
else:
    print("Not Eligible")

#15. 
temp = float(input("Enter temperature in °C: "))

if temp > 30:
    print("It's hot, stay hydrated!")
elif 15 <= temp <= 30:
    print("Enjoy the weather!")
else:
    print("It's cold, wear warm clothes!")

#16.    
item = input("Enter item (Pizza, Burger, Pasta): ").lower()

if item == "pizza":
    print("Price: $10")
elif item == "burger":
    print("Price: $7")
elif item == "pasta":
    print("Price: $8")
else:
    print("Item not available")

#17.
height = float(input("Enter height in feet: "))

if height >= 6:
    print("Selected")
else:
    print("Not Selected")     

#18
age = int(input("Enter age: "))

if age >= 18:
    print("Allowed")
else:
    print("Not Allowed")

#19
username = input("Enter username: ")
password = input("Enter password: ")

if username == "admin" and password == "password123":
    print("Access Granted")
else:
    print("Access Denied")

#20
month = int(input("Enter month number (1-12): "))

if month in [12, 1, 2]:
    print("Winter")
elif month in [3, 4, 5]:
    print("Spring")
elif month in [6, 7, 8]:
    print("Summer")
elif month in [9, 10, 11]:
    print("Autumn")
else:
    print("Invalid month")
    
            