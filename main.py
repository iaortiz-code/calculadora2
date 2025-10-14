#calculadora 
def suma(a, b):
    resultado = a + b
    return resultado
def resta(a, b):
    resultado = a - b 
    return resultado
def multiplicacion(a, b):
    resultado = a * b
    return resultado
def division(a, b):
    resultado = a / b
    return resultado
def potenciacion(a, b):
    resultado = a ** b
    return resultado
def radicacion(numero):
    import math
    resultado = math.sqrt(numero)
    return resultado
def porcentaje(numero, porcentaje):
    resultado = (porcentaje / 100) * numero
    return resultado
def modulo(numerador, denominador):
    resultado = numerador % denominador
    return resultado
def factorial(numero):
    import math
    resultado = math.factorial(numero)
    return resultado
def promedio(lista):
    resultado = sum(lista) / len(lista)
    return resultado
def cm_a_pulgadas(centimetros):
    resultado = centimetros / 2.54
    return resultado
def celsius_a_fahrenheit(celsius):
    resultado = (celsius * 9/5) + 32
    return resultado