# EJERCICIO 1— “Caja del Kiosco”
while True:
    nombre = input("Ingresar nombre del cliente: ").strip()
    if nombre == "":
        print("Error: El nombre no puede estar vacío.")
    elif nombre.isalpha():
        break
    else:
        print("Error: El nombre debe contener solo letras.")

while True:
    cant_str = input("Ingresar cantidad de productos: ").strip()
    if cant_str.isdigit():
        cantidad = int(cant_str)
        if cantidad > 0:
            break
        else:
            print("Error: La cantidad debe ser mayor a 0.")
    else:
        print("Error: Debe ingresar un número entero positivo.")

total_sin_descuento = 0
total_con_descuento = 0

for i in range(1, cantidad + 1):
    print(f"\nProducto {i}:")
    
    while True:
        precio_str = input("   Precio: $").strip()
        if precio_str.isdigit():
            precio = int(precio_str)
            if precio > 0:
                break
            else:
                print("   Error: El precio debe ser mayor a 0.")
        else:
            print("   Error: El precio debe ser un número entero.")
    
    while True:
        descuento = input("   ¿Tiene descuento? (S/N): ").strip().upper()
        if descuento in ["S", "N"]:
            break
        else:
            print("   Error: Debe ingresar solo S o N.")
    
    total_sin_descuento += precio
    
    if descuento == "S":
        precio_con_descuento = precio * 0.9   
    else:
        precio_con_descuento = precio
    
    total_con_descuento += precio_con_descuento

ahorro = total_sin_descuento - total_con_descuento
promedio = total_con_descuento / cantidad

print(f"Cliente: {nombre}")
print(f"Cantidad de productos: {cantidad}")

print(f"Total sin descuentos : ${total_sin_descuento}")
print(f"Total con descuentos : ${total_con_descuento:.2f}")
print(f"Ahorro total         : ${ahorro:.2f}")
print(f"Promedio por producto: ${promedio:.2f}")


# EJERCICIO 2  — “Acceso al Campus y Menú Seguro”
usuario_correcto = "alumno"
clave_correcta = "python123"
intentos = 3
acceso_concedido = False

print("ACCESO AL CAMPUS\n")

while intentos > 0:
    print(f"Intento {4-intentos}/3")
    
    usuario = input("Usuario: ").strip()
    clave = input("Clave: ").strip()
    
    if usuario == usuario_correcto and clave == clave_correcta:
        print("\nAcceso concedido.\n")
        acceso_concedido = True
        break
    else:
        intentos -= 1
        if intentos > 0:
            print("Error: credenciales inválidas.\n")
        else:
            print("Error: credenciales inválidas.")
            print("Cuenta bloqueada.")
            exit()   

while acceso_concedido:
    print("1) Ver estado de inscripción")
    print("2) Cambiar clave")
    print("3) Mostrar mensaje motivacional")
    print("4) Salir")
    
    opcion = input("\nOpción: ").strip()
    
    if not opcion.isdigit():
        print("Error: ingresar un número válido.\n")
        continue
    
    opcion = int(opcion)
    
    if opcion < 1 or opcion > 4:
        print("Error: opción fuera de rango.\n")
        continue
        
    if opcion == 1:
        print("Inscripto\n")
        
    elif opcion == 2:
        print("Cambiar clave")
        while True:
            nueva_clave = input("Nueva clave: ").strip()
            
            if len(nueva_clave) < 6:
                print("Error: mínimo 6 caracteres.\n")
                continue
            
            confirmacion = input("Confirmar nueva clave: ").strip()
            
            if nueva_clave == confirmacion:
                clave_correcta = nueva_clave   
                print("Cambiaste tu clave de acceso.\n")
                break
            else:
                print("Error: las claves no coinciden. Intentar nuevamente.\n")
    
    elif opcion == 3:
        print("Si estudiás con compromiso cada día estás mas cerca de alcanzar tus metas.\n")
    
    elif opcion == 4:
        print("Has salido.")
        break

# EJERCICIO 3 (Alta) — “Agenda de Turnos con Nombres (sin listas)”
lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""

martes1 = ""
martes2 = ""
martes3 = ""

while True:
    operador = input("Ingrese nombre del operador: ").strip()
    if operador == "":
        print("Error: El nombre no puede estar vacío.")
    elif operador.isalpha():
        break
    else:
        print("Error: El nombre debe contener solo letras.")

print(f"\n¡Bienvenido/a, {operador}!\n")

while True:
    print("MENÚ DE AGENDA DE TURNOS")
    print("1. Reservar turno")
    print("2. Cancelar turno")
    print("3. Ver agenda del día")
    print("4. Ver resumen general")
    print("5. Cerrar sistema")
    
    opcion = input("\nOpción: ").strip()
    
    if not opcion.isdigit():
        print("Error: Debe ingresar un número.\n")
        continue
    
    opcion = int(opcion)
    
    if opcion < 1 or opcion > 5:
        print("Error: Opción fuera de rango (1-5).\n")
        continue

    if opcion == 1:
        print("\nReservar turno")
        
        while True:
            dia_str = input("Elegir día (1 = Lunes, 2 = Martes): ").strip()
            if dia_str.isdigit() and dia_str in ["1", "2"]:
                dia = int(dia_str)
                break
            else:
                print("Error: Ingresar 1 para Lunes o 2 para Martes.")
        
        while True:
            nombre_paciente = input("Nombre del paciente: ").strip()
            if nombre_paciente == "":
                print("Error: El nombre no puede estar vacío.")
            elif nombre_paciente.isalpha():
                break
            else:
                print("Error: El nombre debe contener solo letras.")
        
        
        reservado = False
        ya_tiene_turno = False
        
        if dia == 1: 
            
            if nombre_paciente in (lunes1, lunes2, lunes3, lunes4):
                ya_tiene_turno = True
            else:
                
                if lunes1 == "":
                    lunes1 = nombre_paciente
                    reservado = True
                elif lunes2 == "":
                    lunes2 = nombre_paciente
                    reservado = True
                elif lunes3 == "":
                    lunes3 = nombre_paciente
                    reservado = True
                elif lunes4 == "":
                    lunes4 = nombre_paciente
                    reservado = True
        else: 
            if nombre_paciente in (martes1, martes2, martes3):
                ya_tiene_turno = True
            else:
                if martes1 == "":
                    martes1 = nombre_paciente
                    reservado = True
                elif martes2 == "":
                    martes2 = nombre_paciente
                    reservado = True
                elif martes3 == "":
                    martes3 = nombre_paciente
                    reservado = True
        
        if ya_tiene_turno:
            print(f"Error: {nombre_paciente} ya tiene turno ese día.\n")
        elif reservado:
            print(f"Turno reservado correctamente para {nombre_paciente}.\n")
        else:
            print(f"Error: No hay turnos disponibles el {'lunes' if dia == 1 else 'martes'}.\n")

    elif opcion == 2:
        print("\nCancelar turno")
        while True:
            dia = input("Elija día (1 = Lunes, 2 = Martes): ").strip()
            if dia.isdigit() and dia in ["1", "2"]:
                dia = int(dia)
                break
            else:
                print("Error: Ingrese 1 o 2.")
        
        nombre_paciente = ""
        while True:
            nombre_paciente = input("Nombre del paciente a cancelar: ").strip()
            if nombre_paciente == "":
                print("Error: El nombre no puede estar vacío.")
            elif nombre_paciente.isalpha():
                break
            else:
                print("Error: El nombre debe contener solo letras.")
        
        cancelado = False
        
        if dia == 1:  
            if lunes1 == nombre_paciente:
                lunes1 = ""
                cancelado = True
            elif lunes2 == nombre_paciente:
                lunes2 = ""
                cancelado = True
            elif lunes3 == nombre_paciente:
                lunes3 = ""
                cancelado = True
            elif lunes4 == nombre_paciente:
                lunes4 = ""
                cancelado = True
        else:          
            if martes1 == nombre_paciente:
                martes1 = ""
                cancelado = True
            elif martes2 == nombre_paciente:
                martes2 = ""
                cancelado = True
            elif martes3 == nombre_paciente:
                martes3 = ""
                cancelado = True
        
        if cancelado:
            print(f"Turno de {nombre_paciente} cancelado correctamente.\n")
        else:
            print(f"No se encontró turno a nombre de {nombre_paciente} en ese día.\n")

    elif opcion == 3:
        print("\nVer agenda del día")
        while True:
            dia = input("Elija día (1 = Lunes, 2 = Martes): ").strip()
            if dia.isdigit() and dia in ["1", "2"]:
                dia = int(dia)
                break
            else:
                print("Error: Ingresar 1 o 2.")
        
        print(f"\nAgenda del {'Lunes' if dia == 1 else 'Martes'}:")
        if dia == 1:
            print(f"Turno 1: {lunes1 if lunes1 else '(libre)'}")
            print(f"Turno 2: {lunes2 if lunes2 else '(libre)'}")
            print(f"Turno 3: {lunes3 if lunes3 else '(libre)'}")
            print(f"Turno 4: {lunes4 if lunes4 else '(libre)'}")
        else:
            print(f"Turno 1: {martes1 if martes1 else '(libre)'}")
            print(f"Turno 2: {martes2 if martes2 else '(libre)'}")
            print(f"Turno 3: {martes3 if martes3 else '(libre)'}")
        print()

    elif opcion == 4:
        ocup_lunes = 4 - [lunes1, lunes2, lunes3, lunes4].count("")
        disp_lunes = 4 - ocup_lunes
        
        ocup_martes = 3 - [martes1, martes2, martes3].count("")
        disp_martes = 3 - ocup_martes
        
        print("\nRESUMEN GENERAL")
        print(f"Lunes  → Ocupados: {ocup_lunes} | Disponibles: {disp_lunes}")
        print(f"Martes → Ocupados: {ocup_martes} | Disponibles: {disp_martes}")
        
        if ocup_lunes > ocup_martes:
            print("Día con más turnos: Lunes")
        elif ocup_martes > ocup_lunes:
            print("Día con más turnos: Martes")
        else:
            print("Ambos días tienen la misma cantidad de turnos")
        print()

    elif opcion == 5:
        print(f"\n¡Gracias por usar el sistema, {operador}!")
        break

# EJERCICIO 4 — “Escape Room: La Bóveda”
energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
racha_forzar = 0  

print("ESCAPE ROOM: LA BÓVEDA\n")
while True:
    nombre = input("Ingresar tu nombre: ").strip()
    if nombre.isalpha() and len(nombre) > 0:
        print(f"Bienvenido {nombre.capitalize()}.\n")
        break
    else:
        print("Error: El nombre debe contener solo letras (sin números ni símbolos).\n")

print("Tenés 12 horas y 100 unidades de energía para abrir las 3 cerraduras.\n")

while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3 and not (alarma and tiempo <= 3):
    
    print(f"ENERGÍA: {energia} | TIEMPO: {tiempo}h | CERRADURAS ABIERTAS: {cerraduras_abiertas}/3")
    if alarma:
        print("La alarma está activada.")
    if codigo_parcial:
        print(f"Código parcial: {codigo_parcial}")
    
    print("1. Forzar cerradura     (-20 energía, -2 tiempo)")
    print("2. Hackear panel        (-10 energía, -3 tiempo)")
    print("3. Descansar            (+15 energía, -1 tiempo)")
    print("0. Salir del juego")
    
    while True:
        opcion = input("\nElegir una opción: ").strip()
        if opcion.isdigit() and opcion in ["0", "1", "2", "3"]:
            opcion = int(opcion)
            break
        else:
            print("Error: Ingresar solo un número válido (0, 1, 2 o 3).")
    
    if opcion == 0:
        print("Abandonaste la misión.")
        break
    
    elif opcion == 1:
        print("\n→ Forzando la cerradura...")
        
        racha_forzar += 1
        if racha_forzar >= 3:
            print("La cerradura se trabó por forzar demasiado seguido")
            alarma = True
            energia -= 20
            tiempo -= 2
            print("No se abrió ninguna cerradura y se activó la alarma.")
        else:
            if energia < 40:
                print("¡Atención! Tu energía está baja. Hay riesgo de activar la alarma.")
                print("1. Intentar forzar de todos modos")
                print("2. Cancelar")
                print("3. Activar alarma (error)")
                
                while True:
                    riesgo = input("Elegir (1-3): ").strip()
                    if riesgo.isdigit() and riesgo in ["1", "2", "3"]:
                        riesgo = int(riesgo)
                        break
                    else:
                        print("Error: Ingresar solo 1, 2 o 3.")
                
                if riesgo == 3:
                    alarma = True
                    print("¡Activaste la alarma por error!")
                elif riesgo == 2:
                    print("Cancelaste la acción.")
                    racha_forzar -= 1  
                    continue
            
            if not alarma:
                energia -= 20
                tiempo -= 2
                cerraduras_abiertas += 1
                print(f"¡Cerradura abierta! ({cerraduras_abiertas}/3)")
            else:
                energia -= 20
                tiempo -= 2
        
    
    elif opcion == 2: 
        print("\n→ Iniciando hackeo del panel...")
        racha_forzar = 0 
        
        energia -= 10
        tiempo -= 3
        
        for paso in range(1, 5):
            print(f"Paso {paso}/4 completado...")
            codigo_parcial += "A"  
        
        print(f"Código parcial actual: {codigo_parcial}")
        
        if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
            cerraduras_abiertas += 1
            print(f"¡El sistema aceptó el código! Cerradura abierta ({cerraduras_abiertas}/3)")
    
    elif opcion == 3:  
        print("\n→ Descansando...")
        racha_forzar = 0  
        
        tiempo -= 1
        energia += 15
        if energia > 100:
            energia = 100
        
        if alarma:
            energia -= 10
            print("La alarma te generó estrés... perdiste 10 de energía extra.")
        
        print(f"Energía recuperada. Ahora tenés {energia} de energía.")
    
    if alarma and tiempo <= 3 and cerraduras_abiertas < 3:
        print("\n¡EL SISTEMA SE BLOQUEÓ POR COMPLETO!")
        print("La alarma activada y el poco tiempo restante activaron el protocolo de bloqueo.")
        break

if cerraduras_abiertas == 3:
    print("¡FELICITACIONES, AGENTE", nombre.upper() + "!")
    print("Has abierto las 3 cerraduras antes de que se agotaran tus recursos.")
    print("La bóveda está abierta.")
elif alarma and tiempo <= 3:
    print("DERROTA - BLOQUEO TOTAL")
    print("El sistema se bloqueó por la alarma y la falta de tiempo.")
elif energia <= 0:
    print("DERROTA - ENERGÍA AGOTADA")
    print("Te quedaste sin energía.")
elif tiempo <= 0:
    print("DERROTA - TIEMPO AGOTADO")
    print("Se acabó el tiempo.")

# EJERCICIO 5 — “Escape Room:"La Arena del Gladiador" 
print("BIENVENIDO A LA ARENA")

while True:
    nombre = input("Nombre del Gladiador: ").strip()
    if nombre == "":
        print("Error: Solo se permiten letras")
        continue
    if nombre.isalpha():
        break
    else:
        print("Error: Solo se permiten letras")

vida_jugador = 100
vida_enemigo = 100
pociones = 3
danio_pesado_base = 15
danio_enemigo = 12
turno_jugador = True

print("\nINICIO DEL COMBATE")

while vida_jugador > 0 and vida_enemigo > 0:
    
    print(f"\n{nombre} (HP: {vida_jugador}) vs Enemigo (HP: {vida_enemigo}) | Pociones: {pociones}")
    
    if turno_jugador:
        print("Elegir acción:")
        print("1. Ataque Pesado")
        print("2. Ráfaga Veloz")
        print("3. Curar")
        
        while True:
            opcion = input("Opción: ").strip()
            if opcion.isdigit():
                opcion_int = int(opcion)
                if opcion_int in [1, 2, 3]:
                    break
                else:
                    print("Error: La opción debe ser 1, 2 o 3.")
            else:
                print("Error: Ingresar un número válido.")
        
        
        if opcion_int == 1: 
            if vida_enemigo < 20:
                danio = danio_pesado_base * 1.5  
                print(f"¡GOLPE CRÍTICO! Atacaste al enemigo por {danio} puntos de daño!")
            else:
                danio = float(danio_pesado_base)
                print(f"¡Atacaste al enemigo por {danio} puntos de daño!")
            
            vida_enemigo -= danio
        
        elif opcion_int == 2: 
            print("¡Inicias una ráfaga de golpes!")
            for i in range(3):
                vida_enemigo -= 5
                print("Golpe conectado por 5 de daño")
            print("¡Ráfaga completada!")
        
        elif opcion_int == 3:  
            if pociones > 0:
                vida_jugador += 30
                pociones -= 1
                print(f"¡Te has curado 30 puntos de vida! Pociones restantes: {pociones}")
            else:
                print("¡No quedan pociones!")
        
        print("¡El enemigo contraataca por 12 puntos!")
        vida_jugador -= danio_enemigo
        
        if vida_jugador < 0:
            vida_jugador = 0
        if vida_enemigo < 0:
            vida_enemigo = 0

if vida_jugador > 0:
    print(f"¡VICTORIA! {nombre} ha ganado la batalla.")
else:
    print("DERROTA.")