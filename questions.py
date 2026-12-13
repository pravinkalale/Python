# #Q1. Write a Python program to find the smallest of three numbers.

# num1= int(input("Enter number 1 : "))
# num2= int(input("Enter number 2 : "))
# num3= int(input("Enter number 3 : "))

# smallest = min(num1,num2,num3)

# print("smallest:", smallest)


#Q2. Write a Python program to check whether a year is a leap year.

year = int(input("Enter Year: "))

if (year%400 == 0) or (year % 4 == 0 and year%100!=0):
    print("Leap Year")
    
else: 
    print("Not Leap Year ")