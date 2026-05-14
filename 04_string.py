# variables 

my_string_variable = "my string variable"
print(my_string_variable)

my_int_variable = 5
print(my_int_variable)

my_int_to_str_variable = str(my_int_variable)
print(my_int_to_str_variable)
print(type(my_int_to_str_variable))

my_bool_variable = True
print(my_bool_variable)

# concatenasion de variables en un print
print(my_string_variable, str(my_int_variable), my_bool_variable)
print("este es el valor de:", my_bool_variable)

# algunas funciones del sistema 
print(len(my_string_variable))

# variables en una sola linea 
# esto no es una buena practica
name, surname, alias, age  = "alda","ruiz",'mondaman',"28"
print("mi nombre es:",name,"mi apellido es:",surname,"mi edad es:",age," mi alias es:",alias)

# inputs
"""
name = input('what is your name')
age = input('how old are you')
print(name)
print(age)
"""
#cambiamos su tipo
#no es recomendable 
name = 28
age = "mondaman"
print(name)
print(age)

#forzamos el tipo
# no es tipado solo imprime lo ultimo
address: str = "mi direccion"
addres = 32
print(type(addres))

# strings 

letter = 'p'
print(letter)
print(len(letter))

# multiline string = ''' i hope that you are enjoying the 30 day of python challenge. stay tuned for more'''
multiline_string = ''' i hope that you are enjoying the 30 day of 
python challenge. stay tuned for more'''
print(multiline_string)

# string concatenation
first_name = "Alda"
last_name = "Ruiz"
space = ", "    
full_name = first_name + space + last_name
print(full_name)
print(len(full_name))
print(len(first_name))

# secuancia de escape en strings
"""
\n: nueva línea
\t: Tab significa (8 espacios)
\\: Barra invertida
': Comilla simple (')
\": Comillas dobles ("")

"""
print('I hope everyone is enjoying the Python Challenge.\nAre you ?') # line break
print('Days\tTopics\tExercises') # adding tab space or 4 spaces
print('Day 1\t5\t5')
print('Day 2\t6\t20')
print('Day 3\t5\t23')
print('Day 4\t1\t35')
print('This is a backslash  symbol (\\)') # To write a backslash
print('In every programming language it starts with \"Hello, World!\"') # to write a double quote inside a single quote

# formato strings

"""
%s - Cadena de caracteres (o cualquier objeto con una representación en cadena de caracteres, como números)
%d - Números enteros
%f - Números de punto flotante
"%.número de dígitosf" - Números de punto flotante con precisión fija

"""
# Strings only
first_name = 'Asabeneh'
last_name = 'Yetayeh'
language = 'Python'
formated_string = 'I am %s %s. I teach %s' %(first_name, last_name, language)
print(formated_string)

# Strings  and numbers
radius = 10
pi = 3.14
area = pi * radius ** 2
formated_string = 'The area of circle with a radius %d is %.2f.' %(radius, area) # 2 refers the 2 significant digits after the point

python_libraries = ['Django', 'Flask', 'NumPy', 'Matplotlib','Pandas']
formated_string = 'The following are python libraries:%s' % (python_libraries)
print(formated_string) # "The following are python libraries:['Django', 'Flask', 'NumPy', 'Matplotlib','Pandas']"

# Nuevo formato de cadena (str.format)

first_name = 'Asabeneh'
last_name = 'Yetayeh'
language = 'Python'
formated_string = 'I am {} {}. I teach {}'.format(first_name, last_name, language)
print(formated_string)
a = 4
b = 3

print('{} + {} = {}'.format(a, b, a + b))
print('{} - {} = {}'.format(a, b, a - b))
print('{} * {} = {}'.format(a, b, a * b))
print('{} / {} = {:.2f}'.format(a, b, a / b)) # limits it to two digits after decimal
print('{} % {} = {}'.format(a, b, a % b))
print('{} // {} = {}'.format(a, b, a // b))
print('{} ** {} = {}'.format(a, b, a ** b))

# strings and numbers 

radius = 10
pi = 3.14
area = pi * radius ** 2
formated_string = 'The area of circle with a radius {} is {:.2f}.'.format(radius, area) # 2 refers the 2 significant digits after the point
print(formated_string)

# Interpolación de cadenas / f-Strings (Python 3.6+)

a = 4
b = 3
print(f'{a} + {b} = {a +b}')
print(f'{a} - {b} = {a - b}')
print(f'{a} * {b} = {a * b}')
print(f'{a} / {b} = {a / b:.2f}')
print(f'{a} % {b} = {a % b}')
print(f'{a} // {b} = {a // b}')
print(f'{a} ** {b} = {a ** b}')

# strings de python como secuencia de caracteres

# desempaquetando personajes 

language = 'Python'
a,b,c,d,e,f = language
print(a)
print(b)
print(c)
print(d)
print(e)
print(f)

# ['P', 'y', 't', 'h', 'o', 'n'] - convertir un string a una lista de caracteres
# ['0'] [1]  [2]  [3]  [4]  [5]

languaje = 'Python'
first_character = languaje[0]
print(first_character)
second_character = languaje[1]
print(second_character)
third_character = languaje[2]
print(third_character)
fourth_character = languaje[3]
print(fourth_character)
fifth_character = languaje[4]
print(fifth_character)


# si queremos empenzar desde  el estremo derecho podemos usar la indexacinnegtaiva  -1  es el ultimo indice

language = 'Python'
last_letter = language[-1]
print(last_letter) # n
second_last = language[-2]
print(second_last) # o

# segmentacon de strings
# En Python podemos dividir cadenas de texto en subcadenas

language = 'Python'
first_three = language[0:3] # starts at zero index and up to 3 but not include 3
print(first_three) #Pyt
last_three = language[3:6]
print(last_three) # hon
# Another way
last_three = language[-3:]
print(last_three)   # hon
last_three = language[3:]
print(last_three)   # hon

#Invertir una cadena

# Podemos invertir cadenas fácilmente en Python.

greeting = 'Hello, World!'
print(greeting[::-1]) # !dlroW ,olleH

# Saltar caracteres al cortar

language = 'Python'
pto = language[0:6:2] # starts at zero index and up to 6 but not include 6 and step is 2
print(pto) # Pto
