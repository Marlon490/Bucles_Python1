# Bucles en Python
# Ejercicio 1 MRAG

print("\n--- Programa 1: Registro de Asistenncia ---")
# Pedimos la cantidad de empleados
total_empleados =  int(input("Ingrese el numero de empleados a registrar: "))
# Inicializamos el contador
contador = 0
# Lista para almacenar los nombres
asistentes = []

# Inicia el bucle while
while contador < total_empleados:
    # Solicitamos el nombre
    nombre = input(f"Ingree el nombre del empleado #{contador + 1}: ")

    # Agregamos a la lista
    asistentes.append(nombre)

    # Confirmacion de registro
    print(f"{nombre} ha sido registrado.")

    # Incrementamos el contador
    contador += 1
# Mostramos los empleados registrados
print("\nListado completo:")
for persona in asistentes:
    print("- " + persona)
