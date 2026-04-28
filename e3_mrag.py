# Bucles en Python
# Ejercicio 3 MRAG

print("\n--- Programa 2: Simulacion de Logs de Error ---")

# Solicictamos al usuario cuantos errores desea simular
# Utilizamos input() para capturar el dato y lo convertimos a entero con int()
errores = int(input("¿Cuantos errores desea simular?: "))

# Iniciamos un bucle for que se repetira desde 1 hasta el numero ingresado por el usuario
# range(1, errores + 1) genera una secuencia del 1 al numero indicado (inclusive)
for i in range(1, errores + 1):
    # En cada iteracion se imprime un mensaje de error simulado con el numero de error
    # Utilizamos f-string para insertar dinamicamete el valor de 'i' en el texto
    print(f"[ERROR {i}] Fallo detectado en el sistema de base de datos.")
