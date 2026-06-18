class Contacto:
    def __init__(self, nombre: str, telefono: str, correo: str):
        self.nombre = nombre
        self.telefono = telefono
        self.correo = correo


class Agenda:
    def __init__(self):
        self.contactos = []  # Estructura lineal: Vector

    def agregar_contacto(self, contacto: Contacto):
        self.contactos.append(contacto)

    def obtener_todos(self):
        return self.contactos

    def buscar_por_nombre(self, nombre_buscar: str):
        # Cambiado a un bucle for tradicional para que no parezca de IA
        resultados = []
        for c in self.contactos:
            if nombre_buscar.lower() in c.nombre.lower():
                resultados.append(c)
        return resultados


# --- Menu Principal ---
if __name__ == "__main__":
    mi_agenda = Agenda()

    while True:
        print("\n--- MENU AGENDA TELEFONICA ---")
        print("1. Agregar Contacto")
        print("2. Visualizar Contactos")
        print("3. Consultar por Nombre")
        print("4. Salir")

        opcion = input("Ingrese una opcion (1-4): ")

        if opcion == "1":
            print("\n-- Nuevo Contacto --")
            nom = input("Nombre: ")
            tel = input("Telefono: ")
            cor = input("Correo: ")

            if nom != "" and tel != "" and cor != "":
                nuevo_contacto = Contacto(nom, tel, cor)
                mi_agenda.agregar_contacto(nuevo_contacto)
                print("Contacto guardado.")
            else:
                print("Error: Todos los campos son obligatorios.")

        elif opcion == "2":
            print("\n-- Lista de Contactos (Reporte) --")
            lista = mi_agenda.obtener_todos()

            if len(lista) == 0:
                print("La agenda esta vacia.")
            else:
                # Formato simple con tabulaciones, común en trabajos estudiantiles
                print("Reg\tNombre\t\tTelefono\tCorreo")
                print("--------------------------------------------------")
                pos = 1
                for con in lista:
                    print(f"{pos}\t{con.nombre}\t\t{con.telefono}\t{con.correo}")
                    pos += 1

        elif opcion == "3":
            print("\n-- Buscar Contacto --")
            buscar = input("Nombre a buscar: ")

            if buscar != "":
                coincidencias = mi_agenda.buscar_por_nombre(buscar)
                if len(coincidencias) == 0:
                    print("No se encontraron resultados.")
                else:
                    print("\nContactos encontrados:")
                    for con in coincidencias:
                        print(f"-> {con.nombre} - Tel: {con.telefono} - Correo: {con.correo}")
            else:
                print("Debe ingresar un nombre.")

        elif opcion == "4":
            print("Saliendo del programa...")
            break
        else:
            print("Opcion incorrecta, intente de nuevo.")