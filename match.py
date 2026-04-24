#uso y explicaciones de match 

# print("1.- opcion 1")
# print("2.- opcion 2")
# print("3.- opcion 3") 
# op=int(input("ingrese una opcion: "))
# match op:
#     case 1:
#         print("elegiste la opcion 1")
#     case 2:
#         print("elegiste la opcion 2")
#     case 3:
#         print("elegiste la opcion 3")

# op = 0
# total = 0
# print("1.- xbox series x $250.000 1")
# print("2.- playstation 5 $500.000 2")
# print("3.- Nintendo Switch $300.000 3")
# op=int(input("ingrese una opcion: "))
# match op:
#     case 0:
#         print("opcion no valida, intente de nuevo")
#         op=int(input("ingrese una opcion: "))
#     case 1:
#         print("el valor a pagar es $250.000*1.19")
#     case 2:
#         print("el valor a pagar es $500.000*1.19")
#     case 3:
#         print("el valor a pagar es $300.000*1.19")
#     case _:
#         print("opcion no valida")    
#     case 4:
#         print("gracias por su compra") 
#     case _:      
#         print("saliendo del programa")
#     case 5:
#         print("total a pagar es: " + str(total*1.19))
        
        
        
        
        
#  calculadora
#+ - * /
op=0
while op!=5:
    print("1.- suma")
    print("2.- resta")
    print("3.- multiplicacion")
    print("4.- division")
    print("5.- salir")
    op=int(input("ingrese una opcion: "))
    match op:
        case 1:
            num1=int(input("ingrese el primer numero: "))
            num2=int(input("ingrese el segundo numero: "))
            print("el resultado de la suma es: " + str(num1+num2))
        case 2:
            num1=int(input("ingrese el primer numero: "))
            num2=int(input("ingrese el segundo numero: "))
            print("el resultado de la resta es: " + str(num1-num2))
        case 3:
            num1=int(input("ingrese el primer numero: "))
            num2=int(input("ingrese el segundo numero: "))
            print("el resultado de la multiplicacion es: " + str(num1*num2))
        case 4:
            num1=int(input("ingrese el primer numero: "))
            num2=int(input("ingrese el segundo numero: "))
            if num2!=0:
                print("el resultado de la division es: " + str(num1/num2))
            else:
                print("no se puede dividir por cero")    
        case 5:
            print("gracias por usar la calculadora") 
        case _:
            print("opcion no valida, intente de nuevo")        
            
            # prueba