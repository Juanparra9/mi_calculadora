def sumar (a:float, b:float)-> float:
    #La suma de dos numeros
    return a + b

def restar (a:float, b:float)-> float:
    #La resta de dos numeros
    return  a - b

def multiplicar (a:float, b:float)-> float:
    #La multiplicacion de dos numeros
    return a * b

def dividir (a:float, b:float)-> float:
    #La division del primer numero al segundo
    if b == 0:
        raise ValueError("No se puede devividir por cero ")
    return a / b

if __name__ == "__main__":
    print(sumar(5,6)) #11
    print(restar(4,3)) #1
    print(multiplicar(8,3)) #24
    print(dividir(20,4)) #5
    
def potencia (a:float, b:float)-> float:
    #Potencia de a elevado a la b
    return a ** b
print(potencia(6,4)) #1296