#Conditional expression = A one-line shortcut for the if else statement (ternary operator)
#                       Print or assign one off two values based on condition
#                       x if condition else y

#num = 5
#a = 6
#b = 7
#max_num = a if a > b else b
#min_num = a if a < b else b

def get_max_and_min():
    a = float(input("What is your max number: "))
    b = float(input("What is your minimum number: "))
    max_num = a if a > b else b
    min_num =a if a < b else b


    print(f"The maximum number is : {max_num}")
    print(f"The min number is: {min_num}")
    return max_num, min_num
get_max_and_min()

#result = "Even" if num % 2 ==0 else "odd" #if number is divisible by two this means its even otherwise its odd 
#print("positive" if num > 0 else "negative ")
