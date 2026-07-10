#Mini-caso 1 - Cafetería "Aroma"
carta = {
        'C01': ['Espresso', 'caliente', 1800], 
        'C02': ['Jugo Natural', 'fria', 2500], 
        'C03': ['Torta', 'postre', 3200], 
        'C04': ['Capuccino', 'caliente', 2300], 
    } 

def mostrar_menu():
    print("-----MENÚ-----")
    print("1. Ver carta por categoría")
    print("2. Agregar producto al pedido")
    print("3. Ver total del pedido")
    print("4. Quitar producto del pedido")
    print("5. Salir")

def leer_opcion():
    while True:
        try:
            opcion=int(input("Ingrese la opcion (1-5): "))
        except ValueError:
            print("Debe ingresar un número entero positivo.")
        else: 
            if opcion >=1 and opcion <=5:
                return opcion
            else: 
                print("Debe ingresar un número del 1 al 5.")

def ver_carta_categoría():
    categoria = input("Ingrese categoría: ").lower()
    encontrada = False
    print(f"Productos de esta categoria: ")
    for buscar_categoria in carta:
        if carta[buscar_categoria][1] == categoria:
            encontrada =True
            print(carta[buscar_categoria][0])
            print("---------------------")

    if encontrada == False: 
        print("La categoría ingresada no existe. ")
        
def existe_codigo(carta, codigo):
    if codigo in carta:
        return True
    else:
        return False

    
def main():
    
    pedido = []
    while True: 
        mostrar_menu()
        opcion = leer_opcion()
        if opcion == 1:
            ver_carta_categoría()

        elif opcion == 2:
            codigo = input("Ingrese codigo: ").upper()
            if existe_codigo(carta, codigo) == True:
                pedido.append(codigo)
                
            else: 
                print("El código no existe")
            
        elif opcion == 3:
            suma=0
            print("==== RESUMEN PEDIDO ====")
            for codigo in pedido:
                if codigo in carta:
                    precio = int(carta[codigo][2])
                    suma += precio
                    print(f"{carta[codigo][0]:<15}    ${carta[codigo][2]}")
            print("============================")

            print(f"{'TOTAL:':<15} ${suma}")
                  
        elif opcion == 4:
            codigo_2 = input("Ingrese codigo a eliminar: ").upper()
            encontrado = False
            for codigo in pedido:
                if codigo_2 == codigo:
                    encontrado = True
                    pedido.remove(codigo)
            if encontrado == False:
                print("No hay codigo registrado.")
            
             
        elif opcion == 5: 
            print("Usted ha salido del menú.")
            break
        
main()