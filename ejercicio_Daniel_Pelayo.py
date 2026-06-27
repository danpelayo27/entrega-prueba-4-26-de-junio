Coleccion_de_tareas=[]

def menu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Agregar tarea")
    print("2. Buscar tarea")
    print("3. Eliminar tarea")
    print("4. Actualizar estado")
    print("5. Mostrar tareas")
    print("6. Salir")
    print("=====================================")


def Seleccion_usuario():
    try:
        opcion=int(input("Ingrese un numero entero entre 1-6"))
    except:
        print("Debe ingresar un numero entero entre 1-6")

    else:
        if 0 < opcion < 7:
            return opcion
        else:
            print("debe ingresar un numero entero entre 1-6")

def Validacion_descripcion(descripcion):
    return descripcion.strip()!=""

def Validacion_prioridad(prioridad):
    try:
        num=int(prioridad)
    except:
        return False
    else:
        return 1<= num <=10
    
def validacion_tiempo(x):
    try:
        num=float(x)
    except:
        return False
    else:
        return 0 < num
    
def Agregar_tarea(lista_dos):
    descripcion=input("ingrese la tarea que desea agregar")
    if Validacion_descripcion(descripcion) == False:
        print("La respuesta no puede estar vacio")
        return
    if Validacion_prioridad(prioridad) == False:
        print("La prioridad debe ser un numero entero entre 1-10")
        return
    if validacion_tiempo(tiempo) == False:
        print("El tiempo debe ser mayor que 0")
        return
    
    tarea={
        "descripcion":descripcion.strip(),
        "prioridad":int(prioridad),
        "tiempo":float(tiempo),
        "completada":False,

    }
    lista_dos.append(tarea)
    print("Tarea agregada con exito")

def Buscar_tarea(lista,descripcion):
    for i, tarea in enumerate(lista):
        if tarea["descripcion"].upper() ==descripcion.upper().strip():
            return i
    return -1

def Actualizar_estado(lista):
    for tarea in lista:
        if 5<=tarea["prioridad"]<=10:
            tarea["completada"] == True
        else:
            tarea["completada"] == False

while True:
    menu()
    opcion=Seleccion_usuario()
    if opcion==1:
        Agregar_tarea(Coleccion_de_tareas)
    elif opcion==2:
        descripcion=input("Ingrese la descripcion de la tarea a buscar: ").strip()
        indice=Buscar_tarea(Coleccion_de_tareas,descripcion)
        if indice != -1:
            tarea=Coleccion_de_tareas[indice]
            print(f"Descripcion: {tarea["descripcion"]}")
            print(f"Descripcion: {tarea["prioridad"]}")
            print(f"Descripcion: {tarea["tiempo"]}")
            if tarea["Completa"]:
                print("Estado: Completada")
            else:
                print("Estado: Incompleta")
        else:
            print("Tarea no encontrada")
    elif opcion == 3:
        descripcion=input("Ingrese la dscripcion de la tarea que desea eliminar: ")
        indice=Buscar_tarea(Coleccion_de_tareas,descripcion)
        if indice != -1:
            Coleccion_de_tareas.pop(indice)
            print("La tarea ha sido eliminada con exito")
        else:
            print(f"La tarea {descripcion} no se encuentra registrada")
    elif opcion == 4:
        Actualizar_estado(Coleccion_de_tareas)
        print("Todas las tareas han sido actualizadas")
    elif opcion == 5:
        Actualizar_estado(Coleccion_de_tareas)
        for tarea in Coleccion_de_tareas:
            print("=== LISTA DE TAREAS ===")
            print("Descripción: Actualizar página web")
            print("Prioridad: 8")
            print("Tiempo estimado: 4.5")
            print("********************************************")
        if tarea["Completada"]:
            print("Estado: COMPLETADA")
        else:
            print("Estado: INCOMPLETADA")
            print("********************************************")
    elif opcion == 6:
        print("")
        break

