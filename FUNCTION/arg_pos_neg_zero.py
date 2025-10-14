#takes a number as argument and check if a given number is positive, negative or zero.
def check_number(num):
    if num > 0:
        print("The number is positive.")
    elif num < 0:
        print("The number is negative.")
    else:
        print("The number is zero.")

number = float(input("Enter a number: "))
check_number(number)

