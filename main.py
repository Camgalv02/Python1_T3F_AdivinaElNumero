import random

#Configuración inicial del juego
numero_secreto = random.randint(1, 50)
intentos_maximos = 5
rango_min = 1
rango_max = 50

print("======================================")
print(" ¡Bienvenido a Adivina el Número! ")
print("======================================")
print(f"He pensado un número entre {rango_min} y {rango_max}. Tienes {intentos_maximos} intentos para adivinarlo.")
print("") 

for numero_de_intento in range(1, intentos_maximos + 1):
    print(f"--- Intento #{numero_de_intento} de {intentos_maximos} ---")
    
    try:
        intento_del_jugador = int(input(f"Ingresa un número (entre {rango_min} y {rango_max}): "))
    except ValueError:
        print("¡Error! Debes ingresar un número entero. Pierdes un intento.")
        print("")
        continue

    # Comprobar si el jugador acertó y dar pistas
    if intento_del_jugador == numero_secreto:
        print(f"¡FELICITACIONES! ¡Adivinaste el número en el intento #{numero_de_intento}!")
        print(f"El número secreto era {numero_secreto}.")
        break # Termina el juego porque ganó
        
    elif intento_del_jugador < numero_secreto:
        print("El número secreto es MÁS GRANDE. ¡Sigue intentando!")
        
    else: # Si no es igual ni menor, entonces es mayor
        print("El número secreto es MÁS CHICO. ¡Sigue intentando!")
    
    print("") # Espacio para legibilidad

# Esta parte solo se ejecuta si el bucle 'for' termina sin que el jugador gane (sin 'break')
else:
    print("======================================")
    print("¡Oh no! Te quedaste sin intentos.")
    print(f"El número secreto era: {numero_secreto}")
    print("¡Mejor suerte la próxima vez!")