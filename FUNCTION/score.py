#function to take user’s score as argument and determine if they pass or fail (pass if score is above 60, otherwise fails
def func(score):
    if score > 60:
        print("Pass")
    else:
        print("Fail")

func(22)
