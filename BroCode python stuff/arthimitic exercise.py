#circumfrence of a circle 
import math

#formula is 2 * 3.14 2 * radius

radius = float(input("enter the radius of a circle:"))

circumfrence = 2 * math.pi * radius

print(f"The circumfrence is: {round(circumfrence, 2)}cm")



#Area of a circle 

Radius = float(input("Enter the radius of a circle:"))
Area= math.pi * pow(radius,2)

print(f"the radius of the circle is : {round(Area)}cm²")


#hypotanues

#c = srt(a+b^2)

a= float(input("enter side A:"))
b= float(input("Enter side B:"))
c = math.sqrt(pow(a,2) + pow(b,2))

print(f"side C = {c}")