import math
#Part 1

name = "Jacksun Moon"
age = 32
height = 5.8
favorite_color = "Purple"

print (name)
print (age)
print (height)
print (favorite_color)

print (name,age,height,favorite_color)

print (f"My age is: {age:d}")

#right aligned
print(f"My age is: {age:5d}")
#left aligned
print(f"My age is: {age:<5d}")

#across multiple lines
#extra spaces at beginning of line indents
print(f"""
 Name: {name}
 Age: {age}
Height: {height}
Favorite Color: {favorite_color}
""")

radius = 5
circle_area = math.pi * radius ** 2
print(f"The area of the circle is: {circle_area:.1f}")

#Part 2

sqrt_age = math.sqrt(age)
print(f"The square root of my age ({age}) is: {sqrt_age:.7f}")

print(f"The sine of my height is: {math.sin(height):.3f}")
print(f"The cosine of my height is: {math.cos(height):.3f}")

#Part 3
sum = age + 5
difference = height - 4
product = age * height
quotient = height / 2
remainder = age % 3
power = age ** 2

print(f"""
The sum of my age and 5 is: {sum}
The difference between my height and 4 is: {difference}
The product of my age and weight is: {product}
The quotient of my height and 2 is: {quotient}
The remainder of my age divided by 3 is: {remainder}
My age raised to the power of 2 is: {age**2}
""")

#Part 4
#converts F to C
#\u00b0 unicode

fahrenheit = float(input("Plz enter temperature in Fahrenheit: "))
celsius = (fahrenheit - 32) * 5/9
print(f"{fahrenheit}\u00b0F is equal to {celsius:f}\u00b0C")

#project end
