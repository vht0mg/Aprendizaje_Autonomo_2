"""
==================================================================
 PROYECTO  : ADIVINA EL NÚMERO (Búsqueda Binaria)
 MATERIA   : Lógica de Programación
 DOCENTE   : MCS. Lilian Aman
 ESTUDIANTE: Mery Elizabeth Guzmán Ontaneda
 AVANCE    : Paso 1 + Paso 2 — Versión Completa
==================================================================
Descripción general del juego:
La computadora intentará adivinar, en máximo 7 intentos, el número
que el usuario está pensando (entre 1 y 100), usando el algoritmo
de búsqueda binaria (cada intento descarta el 50% del rango).

ALCANCE DE ESTA ENTREGA:
  Paso 1 — Configuración del entorno:
    · Inicialización de variables (bajo, alto, intentos).
    · Mensaje de bienvenida (salida / OUTPUT).
    · Confirmación del usuario (entrada / INPUT).
    · Cálculo e impresión de la primera conjetura.

  Paso 2 — Lógica completa con bucle y condicionales:
    · Estructura repetitiva while para iterar hasta acertar.
    · Estructura condicional if / elif / else para procesar la
      respuesta del usuario ("mayor", "menor", "correcto").
    · Validación de entradas incorrectas.
    · Mensaje de victoria con el número de intentos usados.
    · Opción de reiniciar el juego al terminar.
==================================================================
"""

# ================================================================
# FUNCIÓN PRINCIPAL DEL JUEGO
# ================================================================
def jugar():
    """Ejecuta una partida completa del juego Adivina el Número."""

    # ------------------------------------------------------------------
    # PASO 1 ─ INICIALIZACIÓN DE VARIABLES  (tipo de dato: entero)
    # ------------------------------------------------------------------
    bajo     = 1       # Límite inferior del rango de búsqueda
    alto     = 100     # Límite superior del rango de búsqueda
    intentos = 0       # Contador de intentos realizados por la computadora
    MAX_INTENTOS = 7   # Máximo garantizado por la búsqueda binaria (log₂ 100 ≈ 7)

    # ------------------------------------------------------------------
    # PASO 1 ─ MENSAJE DE BIENVENIDA  (Salida / OUTPUT)
    # ------------------------------------------------------------------
    print("=" * 50)
    print("   BIENVENIDO AL JUEGO: ADIVINA EL NÚMERO")
    print("=" * 50)
    print(f"Piensa un número entre {bajo} y {alto}.")
    print(f"La computadora lo adivinará en máximo {MAX_INTENTOS} intentos")
    print("usando el algoritmo de BÚSQUEDA BINARIA.\n")

    # ------------------------------------------------------------------
    # PASO 1 ─ CONFIRMACIÓN DEL USUARIO  (Entrada / INPUT)
    # ------------------------------------------------------------------
    input("Presiona ENTER cuando ya hayas pensado tu número... ")
    print()

    # ------------------------------------------------------------------
    # PASO 2 ─ BUCLE PRINCIPAL (while)
    #   El bucle se repite mientras la computadora NO haya acertado
    #   y no se hayan agotado los intentos máximos.
    # ------------------------------------------------------------------
    adivinado = False   # Bandera que indica si la computadora acertó

    while not adivinado and intentos < MAX_INTENTOS:

        # ── PASO 1/2 : Calcular la conjetura (punto medio del rango)
        #    Se usa división entera (//) para obtener un número entero.
        medio    = (bajo + alto) // 2
        intentos += 1   # Operador de asignación compuesta: intentos = intentos + 1

        # ── PASO 1/2 : Mostrar la conjetura actual  (Salida / OUTPUT)
        print(f"  Intento {intentos}/{MAX_INTENTOS}  |  Rango actual: [{bajo} - {alto}]")
        print(f"  ¿Tu número es el {medio}?")

        # ── PASO 2 : Validación de entrada con bucle interno
        #    Se pide la respuesta hasta recibir un valor válido.
        respuesta_valida = False
        while not respuesta_valida:
            respuesta = input("  Responde (mayor / menor / correcto): ").strip().lower()

            # ── PASO 2 ─ CONDICIONALES (if / elif / else)
            if respuesta == "correcto":
                # La computadora acertó → salir del bucle principal
                adivinado        = True
                respuesta_valida = True

            elif respuesta == "mayor":
                # El número secreto es MAYOR que la conjetura
                # → Descartar la mitad inferior: nuevo límite bajo
                bajo             = medio + 1
                respuesta_valida = True
                print()

            elif respuesta == "menor":
                # El número secreto es MENOR que la conjetura
                # → Descartar la mitad superior: nuevo límite alto
                alto             = medio - 1
                respuesta_valida = True
                print()

            else:
                # Entrada no reconocida → solicitar de nuevo
                print("  ⚠  Respuesta no válida. Escribe 'mayor', 'menor' o 'correcto'.")

    # ------------------------------------------------------------------
    # PASO 2 ─ RESULTADO FINAL  (Salida / OUTPUT)
    # ------------------------------------------------------------------
    print()
    print("=" * 50)

    if adivinado:
        print(f"  ✓ ¡Lo conseguí! Tu número era el {medio}.")
        print(f"  Lo adiviné en {intentos} intento(s).")
    else:
        # Este bloque solo se alcanza si se agotan los intentos sin acertar
        # (situación que no debería ocurrir con respuestas honestas del usuario)
        print("  Se agotaron los intentos. ¿Respondiste correctamente las pistas?")

    print("=" * 50)


# ================================================================
# BLOQUE DE EJECUCIÓN Y OPCIÓN DE REINICIO
# ================================================================
if __name__ == "__main__":

    continuar = True

    while continuar:
        jugar()   # Ejecutar una partida completa

        print()
        opcion = input("¿Deseas jugar de nuevo? (si / no): ").strip().lower()

        # Condicional para decidir si se repite el juego
        if opcion in ("si", "sí", "s"):
            print("\n" + "─" * 50 + "\n")
            continuar = True
        else:
            continuar = False
            print("\n¡Gracias por jugar! Hasta pronto.\n")