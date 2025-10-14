# function to take user’s age as argument and return the message from the function whether he is minor, adult or senior citizen:
#a.Minor age is less than 18.
def func(age):
    if age <= 18:
        print("Minor Age")
    elif age >= 18 and age <= 60:
        print("Adult age")
    else:
        print("Senior citizen")

func(61)
