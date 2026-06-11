contacto = {
    "Nombre": input("Ingresa Nombre: "),
    "Telefono": input("Ingresa El Numero De Contacto: "),
    "Email": input("Ingrese Correo Elecronico: "),
    "Edad": int(input("Ingresa Tu Edad: "))
}

print("Menu De Opciones: ")
print("[1] Ver Fichas. ")
print("[2] Editar Dato. ")
print("[3] Salir. ")

while True:
        opc = int(input("Ingresa Una Opcion (1/3)"))
        if opc == 1:

            print("El Nombre Es:", contacto["Nombre"])
            print("El Telefono Es:", contacto["Telefono"])
            print("El Email Es:", contacto["Email"]) 
            print("La Edad:", contacto["Edad"])
       

        elif opc == 2:
            editar = input("Ingrese El Campo Que Desea Editar (Nombre, Telefono, Email, Edad): ")
            contacto[editar] = input(f"Ingrese el nuevo valor para {editar}: ")
    
            print("Contacto actualizado:", contacto)
       
    
        else:
            print("Saliendo Del Programa ")
            break




print(contacto)
        


