#logica operators = evaluate multiple conditions(or,and,nott) 
#                   or = at leason one conditions must be true
#                   and = both conditions must be true 
#                   not = inverts the condition(not False, not True)


temp = float(input("What is the temp?: "))
is_raining = False

if temp > 40 or temp< 9 or is_raining:
    print("The outdoor event is canceled")
else:
    print("Youre good to go")




temperature = float(input("What is the temp today?: "))
is_sunny = input("is it sunny outside (Y/N): ")
if is_sunny == "Y" and temp >= 28 and is_sunny:
    print("It is sunny and hot")
elif is_sunny == "Y" and 18 > temp >= 23:
    print("It is warm but sunny")
elif is_sunny == "Y" and temp <= 12:
    print("it is cold but sunny")
elif is_sunny == "Y" and temp >= 35:
    print("It is way too hot and sunny you will turn to dust")
elif is_sunny == "N" and temp >= 28:
    print("It is cloudy and hot")
elif is_sunny == "N" and  18 > temp >=23:
    print("it is warm but cloudy")
elif is_sunny == "N" and temp <= 12:
    print("It is cloudy and cold do not go outside.")



"""""""""
if temp >= 28 and is_sunny:
    print("it's sunny and hot ")
elif temp <= 12 and is_sunny:
    print("It's cold outside but is sunny ")
elif 18 > temp >= 23 and is_sunny:
    print("it is warm outside")
    print("it is sunny")
    if temp >= 28 and not is_sunny:
        print("it s cloudy and hot ")
elif temp <= 12 and is_sunny:
    print("It's cold outside but is sunny ")
elif 18 > temp >= 23 and is_sunny:
    print("it is warm outside")
    print("it is sunny")
"""""""""