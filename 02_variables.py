# operadores arigmeticos

print(3 + 4)
print(3 - 4)
print(3 * 4)
print(3 / 4)
print(10 % 2)
print(20 // 3)
print(2 ** 6)
print(2 ** 4 + 5 / 6 // 10)

print('hola' + "python" + "quetal")
print('hola' + str(5))
print('hola' * 5)

 # operadores comparativos
 
print(3 > 4)
print(3 < 4)
print(3 == 4)

"""
here are some example of valid variable name 
firstname
lastname
age
country
city
first_name
last_name 
capital_city
_if if we want to use reserved word as a variable
year_2021
year2021
current_year_2021
birth_year
num1
num2
# invalid variables names 
first-name
first@name
first$name
num-1
inum
"""
# variables es python 
first_name = 'aldair'
last_name = 'ruiz'
country = 'colombia'
city = 'cartagena'
age = '200'
is_married = True
skills = ['python', 'gcp', 'english', 'german']
person_info = {
    'firstname' : 'alda',
    'lastname' : 'ruiz',
    'country' : 'colombia',
    'city' : 'cartagena'
}

print(person_info)

'''
Let us use the print() and len() built-in functions. Print function takes unlimited number of arguments. An argument is a value which we can be passed or put inside the function parenthesis, see the example below

'''
print('hello, world!') # the next hello, world! is an argument
print('hello', ', ', 'world', '!') # it can take multiple arguments
print(len('hello, world!')) # it takes only on argument 

# Let us print and also find the length of the variables declared at the top:

# printing the values stored in the variables 

print('first name:', first_name)
print('first name lengght:', len(first_name))
print('Last name: ', last_name)
print('Last name length: ', len(last_name))
print('Country: ', country)
print('City: ', city)
print('Age: ', age)
print('Married: ', is_married)
print('Skills: ', skills)
print('Person information: ', person_info)
 
 # Declaring Multiple Variable in a Line
 # multiple variable can also be declared in one line

first_name, last_name, country, city, age, is_married = 'aldair', 'ruiz', 'colombia', 'cartagena', 200, True 
print(first_name, last_name, country, city, age, is_married,)
print('First name:', first_name)
print('Last name: ', last_name)
print('Country: ', country)
print('Age: ', age)
print('Married: ', is_married)
"""
Getting user input using the input() built-in function. Let us assign the data we get from a user into first_name and age variables
"""
first_name = input('What is your name? ')
age = input('How old are you? ')
print(first_name)
print(age)

# data types in python
# python has the following data types:
# numeric data types: int, float, complex
# sequence data types: list, tuple, range
# mapping data type: dict
# set data type: set, frozenset
# boolean data type: bool
first_name = 'aldair' # string
age = 200 # int
height = 1.75 # float
complex_number = 1 + 2j # complex
country = 'colombia' # string
City = 'cartagena' # string

# printing out type of data
print(type(first_name))
print(type(age))
print(type(height))
print(type(complex_number))
print(type(country))
print(type(City))
print(type(is_married))
print(type(skills))
print(type([1, 2, 3, 4, 5]))
print(type({'name':'alda', 'age': 200, 'country': 'colombia'}))
print(type((1, 2, 3, 4, 5)))

"""
Casting: Converting one data type to another data type. We use int(), float(), str(), list, set When we do arithmetic operations string numbers should be first converted to int or float otherwise it will return an error. If we concatenate a number with a string, the number should be first converted to a string. We will talk about concatenation in String section.
"""
# int to float
num_int = 10
print('num_int', num_int)
num_float = float(num_int)
print('num_float:', num_float)

# float to int
gravity = 9.81
print(int(gravity))

# int to string
num_int = 10
print(num_int)
num_str = str(num_int)
print(num_str) 

#string to int or float
num_str = '10.6'
num_float = float(num_str)
num_int = int(num_float)
print('num_int', int(num_str))      # 10
print('num_float', float(num_str))  # 10.6
num_int = int(num_float)
print('num_int', int(num_int))      # 10

# string to list
first_name = 'aldair'
first_name_to_list = list(first_name)
print(first_name_to_list)

#Numbers
#Integers: Integer(negative, zero and positive) numbers Example: ... -3, -2, -1, 0, 1, 2, 3 ...
#Floating Point Numbers(Decimal numbers) Example: ... -3.5, -2.25, -1.0, 0.0, 1.1, 2.2, 3.5 ...
#Complex Numbers Example: 1 + j, 2 + 4j, 1 - 1j


