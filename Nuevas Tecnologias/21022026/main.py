# def calculadora ():
#     sumar
#     restar  
#     dividir
#     multiplicar
#     return resultado
#     print("esto no se ejecutara")

def sumar (a,b):
    resultado = a+b
    return resultado

def restar (a,b):
    return a-b    

def multiplicar (a,b):
    return a*b  

def dividir (a,b):
    if (b==0):
        return "no se puede dividir entre 0"
    return a/b 

def pedir_numero ():
    try:
        nume1 = int(input("dame el primer numero "))
        nume2 = int(input("dame el segundo numero "))
        return nume1, nume2
    except ValueError:
        print("debes ingresar un numero")

continuar = True
while(continuar):
    print("bienvenido a la calculadora, selecciona la operación que desea realizar")
    print("1. sumar")
    print("2. restar")
    print("3. multiplicar")
    print("4. dividir")
    print("5. Salir")

    opcion = input("cual quieres realizar?" )

    if(opcion>="1" and opcion <="4"):
        numero, numero2 = pedir_numero()

    match opcion:
        case "1": print(f"la suma es: {sumar (numero, numero2)}")
        case "2": print(f"la resta es: {restar (numero, numero2)}")
        case "3": print(f"la multiplicación es: {multiplicar (numero, numero2)}")
        case "4": print(f"la division es: {dividir (numero, numero2)}")
        case "5": 
            continuar = False
        case _: print("selecciona una opcion correcta")