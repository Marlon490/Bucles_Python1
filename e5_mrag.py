# Bucles en Python
# Ejercicio 4 MRAG

print("\n--- Programa 2: Puestos por Departamento (anidado) ---")
# Solicitamos al usuario la cantidad total de depertamentos a ingresar
# input() devuelve una cadena, asi que usamos int() para convertirlo a numero entero
departamentos = int(input("¿Cuantos departamentos hay?: "))
# Creamos una lista vacia donde almacenaremos los nombres de los departamentos
nombres_departamentos = []
# Iniciamos un bucle for que se repite una vex por cada departamento
for i in range(departamentos):

    # Solicitamos el nombre del departamento actual
    # Mostramos el numero usando i + 1 (porque range empieza desde 0)
    nombre = input(f"Nombre del departamento # {i + 1}: ")

    # Agregamos el nombre del departamento a la lista creada anteriormente
    nombres_departamentos.append(nombre)

    # Solicitamos al usuario cuantos puestos hay dentro de este departamento
    puestos = int(input(f"¿Cuántos puestos tiene {nombre}? : "))

    # Mostramos un subtitulo antes de listar los puestos del departamento
    print(f"\nPuestos en {nombre}:")