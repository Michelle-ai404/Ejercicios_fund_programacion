#Mini-caso3 - Votación VotaYa
candidatos = {'Marta': 3, 
'Luis': 5,  
'Sofia': 2,}

def mostrar_menu():
    print("---- Menú VotaYa ----")
    print("1. Registrar un voto")
    print("2. Agregar candidato")
    print("3. Mostrar resultados")
    print("4. Mostrar ganador")
    print("5. Salir")

def leer_opcion():
    while True: 
        try:
            opcion= int(input("Ingrese su opcion (1-5): "))
        except ValueError:
            print("Debe ingresar un numero entero positivo.")
            return
        else:
            if opcion>=1 and opcion<=5:
                return opcion
            else:
                print("El numero ingresado debe estar entre 1 y 5.")
                return
            
def registro_voto(nombre):
    if nombre in candidatos:
        candidatos[nombre] += 1
    else: 
        print("El candidato ingresado no existe.")

def agregar_candidato(nombre):
    if nombre.strip == "":
        print("El nombre no puede estar vacío.")
        return
    if nombre in candidatos:
        print("El candidato ya existe.")
        
    else:
        candidatos[nombre]=0
        print("Candidato agregado.") 


def conteo_ganador():
    votos_totales = 0
    max_votos = -1
    ganador =""
    for nombre in candidatos:
        if candidatos[nombre] >= 0:
            votos_totales += candidatos[nombre]

        if candidatos[nombre] > max_votos:
            max_votos =candidatos[nombre]
            ganador = nombre
    
    porcentaje = (max_votos/votos_totales)*100

    print(f"El total de votos es: {votos_totales}")
    print(f"El ganador es: {ganador}, con un {porcentaje}% de los votos.")





def main():
    while True:
        mostrar_menu()
        opcion = leer_opcion()
        
        if opcion == 1:
            nombre = input("Ingrese nombre del candidato a votar: ")
            registro_voto(nombre)

        elif opcion ==2:
            candidato = input("Ingrese al candidato a agregar: ")
            agregar_candidato(candidato)

        elif opcion ==3:
            for nombre, votos in sorted(candidatos.items()):
                print(nombre, votos)


        elif opcion ==4:
            conteo_ganador()

        elif opcion ==5:
            print("Gracias por usar nuestro menú.")
            break    


main()
