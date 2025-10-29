# Python program to create a simple calculator

# 3 steps to build calculator programe
# functions for operations 
# user input
# print result

# Step 1.create functions

# Function to sub two numbers
import utils.transport
import utils.session
def sub(num1, num2) :
    return num1 - num2

# Function to add two numbers
def add(num1, num2) :
    return num1 + num2

# Function to multipy two numbers
def multiply(num1, num2) :
    return num1 *  num2

# Function to divide two numbers
def divide(num1, num2) :
    return num1 // num2

## Function to avgtwo numbers
def avg(num1, num2) :
    return (num1 + num2)/2


# Step-2: user input
print("Please select a operation:\n "\
   "1. Addition\n" \
       "2. Substraction\n" \
       "3. multiply\n" \
           "4. divide\n"\
               "5. avg\n")

select = int(input("Select a operation from 1,2,3,4,5: "))

number1 = int(input("Enter first number: "))
number2 = int(input("Enter second number: "))


# Step-3: print the result
if select == 1:
    print( number1, "+", number2, "=", \
        add(number1, number2))

elif select == 2:
     print( number1, "-", number2, "=", \
        sub(number1, number2))
elif select == 3:
     print( number1, "*", number2, "=", \
        multiply(number1, number2))
elif select == 4:
     print( number1, "//", number2, "=", \
        divide(number1, number2))
elif select == 5:
     print("(", number1, "+", number2, ")", "/","2","=", \
        avg(number1, number2))


