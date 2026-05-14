# dia 2 de 30 en programcion en python

personal_info = {
                  'first_name':'Alda',
                   'last_name':'Ruiz',
                   'country':'Colombia',
                   'age':27,
                   'city':'cartagena',
                    'nombre':'Aldair ruiz julio',
                    'year':1998,
                    'is_married':True,
                    'is_light_on':False,

                }

print(personal_info)

# variables en python
first_name = 'aldair'
last_name = 'ruiz'
country = 'colombia'
city = 'cartagena'
is_married = True 
is_light_on = False

# variables en una sola linea 

name, surname, alias, age  = "alda","ruiz",'mondaman',"28"
print(name, surname, alias, age)

# ejercios de nivel 2

# 1. imprimir el tipo de datos de cada variable
print(type(personal_info))
print(type(name))
print(type(surname))
print(type(alias))
print(type(age))
print(type(is_married))
print(type(is_light_on))

# compara la longitud de tu nombre y apellido

print(len(last_name))
print(len(last_name) > len(first_name))

num_one = 5
num_two = 4
# 3. sumar el numero uno y dos

total = num_one + num_two
print(total)

# 4. restar el numero uno y dos

resta = num_one - num_two
print(resta)

# 5. multiplicar el numero uno y dos

multiplicacion = num_one * num_two
print(multiplicacion)

# 6. dividir el numero uno y dos
division = num_one / num_two
print(division)

# 7. obtener el resto de la división del numero uno y dos
resto = num_one % num_two
print(resto)        

# 8. obtener el cociente de la división del numero uno y dos
cociente = num_one // num_two
print(cociente) 

# 9. elevar el numero uno a la potencia del numero dos
potencia = num_one ** num_two
print(potencia)

# el radio de un circulo es 30, calcula su area y asigna una variable llamada area_of_circle
radio = 30
area_of_circle = 3.14 * radio ** 2
print(area_of_circle)

# calcula la circunferencia de un circulo y asignale el valor a una variable llamada circum_of_circle
circum_of_circle = 2 * 3.14 * radio
print(circum_of_circle) 

# toma el radio como entrada del usuario y calcula el area
radio = float(input("ingresa el radio del circulo: "))
area_of_circle = 3.14 * radio ** 2
print("el area del circulo es: ", area_of_circle)   

# Utilice la función de entrada integrada para obtener el nombre, apellido, país y edad de un usuario y almacene el valor en sus nombres de variables correspondientes.
first_name = input("ingresa tu nombre: ")
last_name = input("ingresa tu apellido: ")
country = input("ingresa tu pais: ")
age = input("ingresa tu edad: ")        

# Ejecuta help('keywords') en la consola de Python o en tu archivo para comprobar las palabras reservadas o palabras clave de Python
help('keywords') 
