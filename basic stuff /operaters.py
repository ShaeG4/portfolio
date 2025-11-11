"""""
x + y # Addition
x - y # Subtraction
x * y # Multiplication
x / y # Division
x % y # Modulus used to get remainder
x ** y # Exponentiation
x // y # Floor Division
x == y # Equal to
x != y # Not equal to
x > y # Greater than
x < y # Less than
x >= y # Greater than or equal to
x <= y # Less than or equal to
x and y # Logical AND
x or y # Logical OR
not x # Logical NOT
x += y # Addition assignment
x -= y # Subtraction assignment
x *= y # Multiplication assignment
x /= y # Division assignment
x %= y # Modulus assignment
x **= y # Exponentiation assignment
x //= y # Floor division assignment
x is y # Identity operator
x is not y # Not identity operator
x in y # Membership operator
x not in y # Not membership operator
"""""

print(5+4)
print(5*4)
print(10//3)

result = (1+2)* 3
print(result)

#assignment operators
x = 10
#x is now assigned to the value of 10

x + 10
#x is now 10 its still the same
# if i did y = x + 10 it would be 20 
print(x)

#should I make coffe right now 
is_cup_empty = False
is_daytime = True 
should_make_coffee = is_cup_empty and is_daytime
print(should_make_coffee)

#should i walk or drive to my destination
distance_metre = 5000 
is_raining = False 
is_far= distance_metre > 3000 #if distance is greater than 3000 metres its far so suggests it should let mee drive 
should_drive = is_raining or is_far
print(should_drive)


#excerise
principal = 240_000 
annual_interest_rate = 0.005
years = 2 

compound_interest = principal * (1 + annual_interest_rate) ** years
print(f"the compound interest is {compound_interest:.2f}")