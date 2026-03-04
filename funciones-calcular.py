import math as match
def sumar(num1, num2):
    resultado = num1 + num2
    print("El resultado de la suma es:", resultado)
    return resultado

def Menu():
    print("====================================================")
    print("||    BIENVENIDO A LA CALCULADORA DE PYTHON       ||")
    print("====================================================")
    print("1. Suma")
    print("2. Resta")
    print("3. Multiplicación")
    print("4. División")
    print("5. Potenciar")
    print("6. Raíz")
    print("7. Porcentaje")
    print("8. Módulo")
    print("9. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        num1 = int(input("Ingrese el primer número: "))
        num2 = int(input("Ingrese el segundo número: "))
        sumar(num1, num2)   
    elif opcion == "2":
        num1 = int(input("Ingrese el primer número: "))
        num2 = int(input("Ingrese el segundo número: "))
        resultado = num1 - num2
        print("El resultado de la resta es:", resultado)
    elif opcion == "3":     
        num1 = int(input("Ingrese el primer número: "))
        num2 = int(input("Ingrese el segundo número: "))
        resultado = num1 * num2
        print("El resultado de la multiplicación es:", resultado)
    elif opcion == "4":
        num1 = int(input("Ingrese el primer número: "))
        num2 = int(input("Ingrese el segundo número: "))
        if num2 != 0:
            resultado = num1 / num2
            print("El resultado de la división es:", resultado)
    elif opcion == "5":
        num1 = int(input("Ingrese el primer número: "))
        num2 = int(input("Ingrese el segundo número: "))
        if num2 != 0:
            resultado = num1 ** num2
            print("El resultado de la potencia es:", resultado)
    elif opcion == "6":
        num1 = int(input("Ingrese el primer número: "))
        if num1 >= 0:
            resultado = match.sqrt(num1)
            print("El resultado de la raíz es:", resultado)
        else:
            print("Error: No se puede calcular la raíz cuadrada de un número negativo.")
    elif opcion == "7":
        num1 = int(input("Ingrese el primer número: "))
        num2 = int(input("Ingrese el segundo número: "))
        porcentaje = (num1 * num2) / 100
        print("El resultado del porcentaje es:", porcentaje)
    elif opcion == "8":
        num1 = int(input("Ingrese el primer número: "))
        num2 = int(input("Ingrese el segundo número: "))
        modulo = num1 % num2
        print("El resultado del módulo es:", modulo)
    elif opcion == "9":
        print("Saliendo del programa...")
    else:
        print("Opción no válida. Por favor, seleccione una opción del 1 al 9.")

def new_func(num1, num2):
    resultado = num1 ** num2
    return resultado
if __name__ == "__main__":
    Menu()

    def restar(num1, num2):
        rest = num1 - num2
        print("El resultado de la resta es: ", rest)    
        return rest
    
    def multiplicar(num1, num2):
        mult = num1 * num2
        print("El resultado de la multiplicacion es: ", mult)
        return mult
    
    def dividir(num1, num2):
        residuo = num1 / num2
        print("El resultado de la divicion es: ", residuo)
        return residuo
    
    def raiz(num1, num2):
        raiz_cuadrada = num1 ** (1/num2)
        print("El resultado de la raiz es : ", raiz_cuadrada)
        return raiz_cuadrada 

    def potenciar(num1, num2):
        elevado = num1 ** num2
        print("El resultado de la potencia es: ", elevado)
        return elevado
    
    def porcentaje(num1, num2):
        porcentaje = (num1 * num2) / 100
        print("El resultado del porcentaje es: ", porcentaje)
        return porcentaje
    
    def modulo(num1, num2):
        modulo = num1 % num2
        print("El resultado del modulo es: ", modulo)
        return modulo