# declara tu edad como variable entera 

age = 27

# declara tu altura como variable de tipo float

height = 1.82

# declara un variable que almacene un  numero complejo 
complex_number = 1 + 4j

# Escribe un script que le pida al usuario que ingrese la base y la altura del triángulo y calcule el área de este triángulo (área = 0.5 x base x altura).

base = float(input('Ingrese la base del triangulo: '))
height = float(input('Ingrese la altura del triangulo: '))
area = 0.5 * base * height  # logica del script
print('El área del triángulo es:', area)    

# escribe un script  donde pide su peso en kilos y su estatura en metros y calcula su Imc = peso / estatura ** 2

weight = float(input('ingrese su peso en kilos:'))
height = float(input('ingrese su estatura en metros:'))
imc = weight / height ** 2
print('su Imc es:', imc)  # uso string normal para mostrar

#Escribe un script que le pida al usuario que ingrese los lados a, b y c del triángulo. Calcula el perímetro del triángulo (perímetro = a + b + c).

side_a = float(input('ingrese el lado a del triangulo:'))
side_b = float(input('ingrese el lado b del triangulo:'))
side_c = float(input('ingrese el lado c del triangulo:'))
perimeter = side_a + side_b + side_c
print(f'el perimetro del triangulo es: {perimeter}') # uso f-string una forma moderna de python

# obten la longitud y el ancho de un rectangulo
length = 30.5
width = 22
area = length * width
print(f"El area del rectangulo es: {area}")
perimeter = 2 * (length + width)
print(f"El perimeter del rectangulo es: {perimeter}")

#Obtén el radio de un círculo usando la instrucción. Calcula el área (área = pi xr xr) y la circunferencia (c = 2 x pi xr) donde pi = 3.14.
pi = 3.14
radius = float(input('ingrese el radio del circulo:'))
circunference = 2 * pi * radius
area =pi * radius ** 2
print(f'El area del circulo es: {area}')
print(f'La circunferencia del circulo es: {circunference}')

#Calcula la pendiente, la intersección con el eje x y la intersección con el eje y de y = 2x -2

m = 2 # la pendiente 
b = -2 # la interseccion con el eje y
slope = m
y_intercept = b # Para encontrar la intersección con el eje y,
x_intercept = -b / m # Para encontrar la intersección con el eje x, se establece y = 0 y se resuelve para x
print(f"Pendiente: {slope}")
print(f"Intersección con el eje y: {y_intercept}")
print(f"Intersección con el eje x: {x_intercept}")

"""
Script para calcular los elementos de una ecuación lineal (y = mx + b).
Calcula pendiente, intersección en Y e intersección en X.  con input 
"""
# captura del usuario

y_intercept = float(input('ingresa la interseccion en y (b) :'))
slope = float(input('ingresa la pendiente (m) :'))

# Lógica de cálculo: Despeje de X cuando Y es 0 (0 = mx + b -> x = -b/m)
x_intercept = -y_intercept / slope

# Salida de resultados con f-strings
print(f"\nResultados de la ecuacion:")
print(f"Pendiente (m): {slope}")
print(f"Intersección con el eje Y (b): {y_intercept}")
print(f"Intersección con el eje X: {x_intercept}")

"""
La pendiente es (m = y2-y1/x2-x1). 
Calcula la pendiente y la distancia euclidiana entre el punto (2, 2) y el punto (6,10).
"""
y1 = 2
x1 = 2 
y2 = 10
x2 = 6
# Aplicando la fórmula de la pendiente: (y2 - y1) / (x2 - x1)

distance = (y2 - y1) / (x2 - x1)
print(f'La pendiente es: {distance}')


# importamos math para usar la función sqrt para calcular la distancia euclidiana
import math

# captura del usuario

x1 = float(input("ingresa el valor de X1:"))
y1 = float(input("ingresa el valor de Y1:"))
x2 = float(input("ingresa el valor de X2:"))
y2 = float(input("ingresa el valor de Y2:"))

# logica de calculo 

# 1 pendiente slope
pendiente = (y2 - y1) / (x2 - x1)

# 2 distance euclidiana = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
# Usamos math.sqrt o elevamos a ** 0.5

distance = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)

# salida de resultados con f-strings
print(f"\n---Resultados ---:")
print(f'pendiente (m) {slope}')
print(f"distance euclidiane: {distance:.2f}") # el .2f es para mostrar solo 2 decimales 

# Calcula el valor de y (y = x^2 + 6x + 9). Intenta usar diferentes valores de x y averigua para qué valor de x y será igual a 0.

# definimos los valore de x que queremos probar 

x_values = [ 4, -6, 7, -3, 0]

print("probando valores para y = x^2 + 6x + 9:")
#Calcula el valor de y (y = x^2 + 6x + 9). Intenta usar diferentes valores de x y averigua para qué valor de x y será igual a 0.

for x in x_values: # este bucle prueba cada valor de x en la linea x_values
    y = x**2 + 6*x + 9
    print(f"Si x = {x}, entonces y es = {y}")

#  compara la longitud de 'python' y 'dragon' usando operadores de comparación

print(len('python'))
print(len('dragon'))
print(len("python") > len("dragon"))

#Utilice el operador "and " para comprobar si "on" se encuentra tanto en "python" como en "dragon".

print('on' in 'python' and 'on' in 'dragon')

# operador in para verificar si jerga esta dentro del texto

print("jerga" in "Espero que este curso no esté lleno de jerga")

# encontrar la longitud 

longitud = len("python")

#convertir a float

float_num = float(longitud)

#convertir a string
str_num = str(float_num)

# verificamos los resultados 

print(f"longitud: {longitud}, tipo: {type(longitud)}")
print(f"float_num: {float_num}, tipo: {type(float_num)}")
print(f"str_num: {str_num}, tipo: {type(str_num)}")

"""Los números pares son divisibles por 2 y el resto es
 cero. ¿Cómo se comprueba si un número es par o 
 impar usando Python?"""

numero = int(input("ingresa un numero para saber si es par i impar: "))
if numero % 2 == 0:
    print(f"el numero {numero} es par")
else:
    print(f"el numero {numero} es impar")


"""
Comprueba si la división entera de 7 entre 3 es igual
 al valor entero convertido de 2,7.
"""
division_entera = 7 // 3
valor_convertido = int(2.7)

resultado = division_entera == valor_convertido

# salida resultados 

print(f" el resultado de divion entera : {division_entera}")
print(f" el resultado de valor convertido: {valor_convertido}")
print(f" son iguales? {resultado}")

# Comprueba si el tipo de '10' es igual al tipo de 10.
print(type('10') == type(10))

# Comprueba si int('9.8') es igual a 10

print(int(float('9.8')) == 10)


# Escribe un script que le pida al usuario que ingrese las horas y la tarifa por hora. ¿Calcula el salario de la persona?

# preguntamos al usuario si deseas calcular su salario
respuesta = input("¿Deseas calcular tu salario? (s para si/ n para no): ").lower()

if respuesta == "s":
    # si la respuesta es "s" se ejecuta esta parte  

    horas = float(input(f"ingresa horas trabajadas: "))
    tarifa = float(input(f"ingresa tarifa por hora: "))
    salario = horas * tarifa
    print(f"El salario es: ${salario:.2f}")
else:
    # si la respuesta es cuslquier otra cosa como "n" se ejecuta esto
    print("¡Entendido! Si cambias de opinión, no dudes en calcular tu salario más tarde.")
print("¡Gracias por usar el calculador de salario!")

"""
Escribe un script que le pida al usuario que ingrese el número de años. 
Calcula el número de horas que
una persona puede vivir. Supón que una persona puede vivir cien años
"""

# preguntamos al usuario si quiere cunatas horas puede vivir una persona
 
pregunta = input("¿Quieres saber cuantas horas puede vivir una persona? (s para si/ n para no): ").lower()

if pregunta == "s":
    años = int(input("ingresa el número de años: "))
    # si la respuesta es "s" se ejecuta esta parte 

    if años > 100:
        print("¡Wow! Eso es mucho tiempo. ¡Eso es impresionante!")
    horas_por_año = 365.25 * 24
    horas_de_vida = años * horas_por_año
    print(f"Una persona de {años} años ha vivido aproximadamente {horas_de_vida} horas.")

else:
    # si la respuesta es cuslquier otra cosa como "n" se ejecuta esto
    print("¡Entendido! Si cambias de opinión, no dudes en calcular las horas de vida más tarde.")
print("¡Gracias por usar el calculador de horas de vida!")


# Script para generar una tabla de potencias (n, 1, n, n^2, n^3)

# Usamos un bucle for para recorrer los números del 1 al 5
for i in range(1, 6):
    # calculamos cada columna 
    col1 = i  # el numero actual
    col2 = 1 # i**0 siempre es 1
    col3 = i  #  i**1 es el mismo numero
    col4 = i ** 2 # el numero al cuadrado
    col5 = i ** 3 # el numero al cubo

    # imprimimos la fila completa por espacios
    print(f"{col1} {col2} {col3} {col4} {col5}")