#Mini-caso2 - Gimnasio "FitZone"
socios = { } 

def mostrar_menu():
    print("====== Gimnasio FitZone =====")
    print("1. Registrar nuevo socio")
    print("2. Registrar visita")
    print("3. Listar socios por plan")
    print("4. Socio con más visitas")
    print("5. Salir")
def leer_opcion():
    while True: 
        try: 
            opcion=int(input("Ingrese opcion (1-5): "))
        except ValueError:
            print("Debe ingresar un número entero positivo.")
            return
        else:
            if opcion>=1 and opcion<=5:
                return opcion
            else: 
                print("Debe ingresar un número entre 1 y 5.")
                return

#validaciones
def validar_rut(rut, socios):
    rut_limpio = rut.strip()
    if len(rut) != 9:
        print("El rut debe contener 9 caracteres.")
        return False

    if rut_limpio == "":
        print("El rut no puede estar vacío o contener solo espacios.")
        return False
   
    if rut in socios:
        print("El rut ya está en nuestra base de datos")
        return False
    return True

def validar_nombre(nombre):
    if nombre.strip() != "":
            return True
    else:
        print("El nombre no puede estar vacío.")
        return False
    
def validar_plan(plan):
    if plan.strip() != "":
            return True
    else:
        print("El plan no debe estar vacio")
        return False

    
def agregar_socio(rut, nombre, plan):
    if validar_rut(rut, socios) and validar_nombre(nombre) and validar_plan(plan):
        socios[rut] = [nombre, plan, 0]

def registrar_visita(socios, rut):
    if rut in socios:
        socios[rut][2] += 1

    else:
        print("Socio no registrado.")
        
def despliegue_plan(socios, plan):
    encontrado = False

    print(f"----- Plan {plan} -----")

    for rut in socios:
        if socios[rut][1] == plan:
            print(socios[rut][0])
            encontrado = True

    if not encontrado:
        print("No hay socios registrados en este plan.")

def socio_mas_visitas(socios):
    if not socios:
        print("No hay socios registrados en el sistema.")
        return
    
    mayor_visitas = -1
    nombre_mayor = ""

    for rut, datos in socios.items(): 
        visitas = datos[2]
        nombre = datos[0]
        
        if visitas > mayor_visitas:
            nombre_mayor = nombre
            mayor_visitas= visitas

    print(f"El socio con más visitas es: {nombre_mayor}\ncon un total de {mayor_visitas} visitas.")


def main():
    while True:
        mostrar_menu()
        opcion = leer_opcion()

        if opcion == 1:
            rut=input("Ingrese Rut: ").strip().upper()
            nombre=input("Ingrese Nombre: ")
            plan=input("Ingrese Plan: ")
            agregar_socio(rut, nombre, plan)
            
        elif opcion ==2:
            rut=input("Ingrese Rut: ").strip().upper()
            registrar_visita(socios, rut)

        elif opcion ==3:
            plan = input("Ingrese el plan: ").strip().lower()
            despliegue_plan(socios, plan)
            
        elif opcion ==4:
            print("-----SOCIO CON MÁS VISITAS-----")
            socio_mas_visitas(socios)

        elif opcion ==5: 
            print("Usted ha salido del programa.")
            break

main()