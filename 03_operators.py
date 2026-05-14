# boolean 

print(True)
print(False)    

# operadores 

# assigmnment operators
"""
x = 5
x +=3
x-= 3  
x *= 3
x /= 3  
x %= 3
x //= 3
x **= 3
x &= 3
x |= 3
x ^= 3
x >>= 3
x <<= 3
"""
# arithmetic operators

'''x = y # addition
x-y # subtraction
x*y # multiplication
x/y # division
x%y # modulus
x**y # exponentiation
x//y # floor division
'''

# arithmetic operators in python 
#integers

print('addition: ', 3 + 2)
print('subtraction: ', 3 - 2)
print('multiplication: ', 3 * 2)
print('division: ', 3 / 2)
print('modulus: ', 3 % 2)
print('exponentiation: ', 3 ** 2)
print('floor division: ', 3 // 2)   

# floating numbers 

print('float point number, pi', 3.14)
print('floating point number, gravity', 9.81)

# complex numbers

print('complex number', 1 + 2j)
print('multiplying complex numbers', (1 + 2j) * (2 + 3j))

# Declaring the variable at the top first

a = 3 # a is a variable name and 3 is an integer data type
b = 2 # b is a variable name and 3 is an integer data type

# Arithmetic operations and assigning the result to a variable
total = a + b
diff = a - b
product = a * b
division = a / b
remainder = a % b
floor_division = a // b
exponential = a ** b

# I should have used sum instead of total but sum is a built-in function - try to avoid overriding built-in functions
print(total) # if you do not label your print with some string, you never know where the result is coming from
print('a + b = ', total)
print('a - b = ', diff)
print('a * b = ', product)
print('a / b = ', division)
print('a % b = ', remainder)
print('a // b = ', floor_division)
print('a ** b = ', exponential)

print('== Addition, Subtraction, Multiplication, Division, Modulus ==')

# Declaring values and organizing them together
num_one = 3
num_two = 4

# Arithmetic operations
total = num_one + num_two
diff = num_two - num_one
product = num_one * num_two
div = num_two / num_one
remainder = num_two % num_one

# Printing values with label
print('total: ', total)
print('difference: ', diff)
print('product: ', product)
print('division: ', div)
print('remainder: ', remainder)

# Calculating area of a circle
radius = 10                                 # radius of a circle
area_of_circle = 3.14 * radius ** 2         # two * sign means exponent or power
print('Area of a circle:', area_of_circle)

# Calculating area of a rectangle
length = 10
width = 20
area_of_rectangle = length * width
print('Area of rectangle:', area_of_rectangle)

# Calculating a weight of an object
mass = 75
gravity = 9.81
weight = mass * gravity
print(weight, 'N')                         # Adding unit to the weight

# Calculate the density of a liquid
mass = 75 # in Kg
volume = 0.075 # in cubic meter
density = mass / volume # 1000 Kg/m^3
print(density, 'Kg/m^3') # Adding unit to the density

# operadores de comparación

print(3 > 2)
print(3 >= 2)
print(3 < 2)
print(3 <= 2)
print(3 == 2)
print(3 != 2)
print(len('mango') == len('avocado'))
print(len('mango') != len('avocado'))
print(len('mango') < len('avocado'))
print(len('milk') == len('meat'))
print(len('milk') != len('meat'))
print(len('milk') < len('meat'))    
print(len('milk') > len('meat'))

# comparing something either a True or False

print('True == True: ', True == True)
print('True == False: ', True == False)
print('False == False: ', False == False)

"""
es : Devuelve verdadero si ambas variables son el mismo objeto (x es y)
no es : Devuelve verdadero si ambas variables no son el mismo objeto (x no es y).
in : Devuelve verdadero si la lista consultada contiene un determinado elemento (x en y).
not in : Devuelve True si la lista consultada no tiene un determinado elemento (x not in y)

"""

print('1 is 1', 1 is 1)
print('1 is not 2', 1 is not 2)
print('A in Asabeneh', 'A' in 'Asabeneh')
print('B in Asabeneh', 'B' in 'Asabeneh')
print('B not in Asabeneh', 'B' not in 'Asabeneh')
print( 'coding' in 'coding for all')
print('a in an : ', 'a' in 'an')
print('4 is 2 ** 2: ', 4 is 2 ** 2)

"""
Operadores lógicos
A diferencia de otros lenguajes de programación, Python utiliza las palabras clave ` and` , `or` y ` not` para los operadores lógicos. Los operadores lógicos se utilizan para combinar sentencias condicionales
and: Devuelve True si ambas declaraciones son verdaderas
or: Devuelve True si una declaración es verdadera
not: Devuelve True si la declaración es falsa

"""
print(3 > 2 and 4 > 3)
print(3 > 2 and 4 < 3)
print(3 < 2 and 4 < 3)
print('True and True: ', True and True)
print(3 > 2 or 4 < 3)
print(3 > 2 or 4 < 3)
print(3 < 2 or 4 < 3)
print('True or false: ', True or False)
print('not 3 >2')
print( not True)
print(not False)
print(not not True)
print(not not False)
