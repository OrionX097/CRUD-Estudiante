from controlador.estudiante_controlador import EstudianteControlador
from servicio.estudiante_servicio import EstudianteServicio


def mostrar_estudiantes():
    estudiantes = EstudianteControlador.listar()
    print("\nID | Nombre | Apellido | dni | fecha Nacimiento")
    print("-------------------------------------------------")
    for estudiante in estudiantes:
        print(f"{estudiante.id} | {estudiante.nombre} | {estudiante.apellido} | {estudiante.dni} | {estudiante.fechanac}")
    print()

def borrar_estudiante():
    id_estudiante = input("Ingrese el ID del estudiante a actualizar:")

    if not id_estudiante.isdigit():
        print("ID invalido.\n")
        return
    
    eliminado = EstudianteControlador.eliminar(int(id_estudiante))
    if eliminado:
        print("Estudiante eliminado correctamente. \n")
    else:
        print("No se encontro un estudiante con ese ID. \n")


def actualizar_estudiante():
    id_estudiante = input("Ingrese el ID del estudiante a actualizar:")

    if not id_estudiante.isdigit():
        print("ID invalido.\n")
        return

    nombre = input("Nuevo nombre (Dejar vacio para no cambiar):")
    apellido = input("Nuevo apellido (Dejar vacio para no cambiar):")
    dni = input("Nueva dni (Dejar vacio para no cambiar):")
    fechanac = input("Nuevo fecha de nacimiento(Dejar vacio para no cambiar):")

    actualizado = EstudianteControlador.actualizar(
        int(id_estudiante),
        nombre if nombre else None,
        apellido if apellido else None,
        int(dni) if dni.isdigit() else None,
        fechanac if fechanac else None,
    )

    if actualizado:
        print("Estudiante actualizado correctamente")
    else:
        print("No se encontro un estudiante con ese ID o no se pudo actualizar \n")


def agregar_estudiante():
    nombre = input("Nombre:")
    apellido = input("Apellido:")
    dni = input("DNI:")
    fechanac = input("Fecha nacimiento:")

    if not nombre or not apellido or not dni or not fechanac:
        print("Datos invalidos")
    else:
        EstudianteControlador.crear(nombre,apellido,dni,fechanac)
        print("Estudiante agregado.\n")
    
def main():
    while True:
        print("=== Sistema de Estudinte ===")
        print("1. Listar Estudiante")
        print("2. Agregar Estudiante")
        print("3. Actualizar Estudiante")
        print("4. Eliminar Estudiante")
        print("5. Salir")
        opcion = input("Opción: ")

        if opcion == "1":
            mostrar_estudiantes()
        elif opcion == "2":
            agregar_estudiante()
        elif opcion == "3":
            actualizar_estudiante()
        elif opcion == "4":
            borrar_estudiante()
        elif opcion == "5":
            print("¡Chau!")
            break

        else:
            print("Opción no válida.\n")


    
if __name__ == "__main__":
    EstudianteServicio.crear_tabla()
    main()



