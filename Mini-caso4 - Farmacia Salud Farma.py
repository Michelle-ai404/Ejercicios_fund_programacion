#Mini-caso4 - Farmacia Salud Farma
medicamentos = { 
'M1': ['Paracetamol', 1200, 10, 5], 
'M2': ['Ibuprofeno',  2000,  3, 4], 
'M3': ['Vitamina C',  3500,  0, 2], 
}
def mostrar_menu():
    print("-----Salud Farma-----")
    print("1. Vender medicamento")
    print("2. Reponer stock")
    print("3. Ver medicamentos con stock bajo")
    print("4. Valor total del inventario")
    print("5. Salir")

def leer_opcion():
    while True:
        try: 
            opcion = int(input("Ingrese opcion (1-5): "))
        except:
            print("Debe ingresar un numero entero positivo.")
            
        else: 
            if opcion >=1 and opcion <=5: 
                return opcion
            else: 
                print("La opcion debe ser un número entre 1 y 5.")
                
            
def validar_codigo():
        while True:
            codigo = input("Ingrese codigo: ").strip().upper()
            if codigo == "": 
                print("El codigo no debe contener espacios vacios.")
            elif codigo not in medicamentos: 
                print("El codigo ingresado no existe. Reintente.")
                
            else: 
                return codigo
            

def validar_cantidad():
        while True:
            try:
                cantidad = int(input("Ingrese cantidad: "))
            except ValueError:
                print("El codigo debe ser un número entero positivo.")
                
            else: 
                if cantidad > 0:
                    return cantidad
                else:
                    print("La cantidad debe ser un número entero positivo")
                    
            
def vender(medicamentos, codigo, cantidad):
    if codigo in medicamentos:
        stock = medicamentos[codigo][2]
        if cantidad > stock:
            print("No hay stock suficiente.")
        else: 
            medicamentos[codigo][2] = stock - cantidad
            print("Venta realizada con éxito.")
    else: 
        print("El codigo ingresado no existe en el sistema")

def reponer_stock(medicamentos, codigo, cantidad):
    if not codigo in medicamentos:
        print("No existe ese código.")
    else:
        medicamentos[codigo][2] += cantidad

def stock_bajo():
    for stock in medicamentos: 
        if medicamentos[stock][2]<medicamentos[stock][3]:
            print(f"Alerta, reposicion urgente de {medicamentos[stock][0]}")

def valor_total():
    total = 0
    for stock in medicamentos: 
        total += medicamentos[stock][1]*medicamentos[stock][2]

    print(f"El valor total del inventario es: ${total}")
        
        
def main():
    while True: 
        mostrar_menu()
        opcion = leer_opcion()

        if opcion ==1: 
            codigo = validar_codigo()
            cantidad=validar_cantidad()
            vender(medicamentos, codigo, cantidad)

        elif opcion ==2:
            codigo = validar_codigo()
            cantidad = validar_cantidad()
            reponer_stock(medicamentos, codigo, cantidad)

        elif opcion ==3:
            stock_bajo()

        elif opcion ==4:
            valor_total()

        elif opcion ==5:
            print("Usted ha salido del programa.")
            break

main()