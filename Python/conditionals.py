a=1
b=2

if a > b: #operators >,<,>=,<=,==,!=
    print("Yes")
else:
    print("No")

def check_even_odd(num): 
    if num % 2 == 0:
        return "Even"
    else:
        return "Odd"
print(check_even_odd(10))
print(check_even_odd(7))