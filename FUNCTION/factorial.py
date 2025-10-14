#function to compute factorial of a given number using recursion technique.
def func(num):
    if num == 0 or num == 1:   
        return 1
    else:
        return num * func(num - 1)  

print(func(3))  
print(func(8))  
