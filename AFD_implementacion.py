# -*- coding: utf-8 -*-
"""
============================================================
  IMPLEMENTACIÓN DE UN AUTÓMATA FINITO DETERMINISTA (AFD)
  Materia: Lenguajes y Autómatas
============================================================

Un AFD (Autómata Finito Determinista) es una 5-tupla:
    AFD = (Q, Σ, δ, q0, F)

Donde:
    Q  → Conjunto finito de estados
    Σ  → Alfabeto (conjunto finito de símbolos)
    δ  → Función de transición: Q × Σ → Q
    q0 → Estado inicial (q0 ∈ Q)
    F  → Conjunto de estados de aceptación (F ⊆ Q)

El programa lee una cadena simbolo a simbolo, aplica la funcion
de transicion d en cada paso y al finalizar determina si la cadena
es aceptada (si el estado actual pertenece a F) o rechazada.
"""

import sys
import random   # Necesario para la generación aleatoria de la tabla de transiciones

# Reconfigurar stdout para soportar UTF-8 en terminales Windows
sys.stdout.reconfigure(encoding='utf-8')


# ============================================================
# SECCIÓN 1: DEFINICIÓN DEL AFD
# ============================================================
# Aquí se define la estructura del autómata como un diccionario
# de Python. Cada componente de la 5-tupla se almacena por separado.

def crear_afd(estados, alfabeto, transiciones, estado_inicial, estados_aceptacion):
    """
    Crea y retorna un diccionario que representa un AFD.

    Parámetros:
        estados (set)             : Conjunto de estados Q. Ej: {'q0', 'q1', 'q2'}
        alfabeto (set)            : Conjunto de símbolos Σ. Ej: {'a', 'b'}
        transiciones (dict)       : Tabla δ como diccionario anidado.
                                    Forma: { estado: { símbolo: estado_destino } }
        estado_inicial (str)      : Estado inicial q0.
        estados_aceptacion (set)  : Conjunto de estados F.

    Retorna:
        dict: Representación del AFD.
    """
    afd = {
        'Q'  : estados,            # Conjunto de todos los estados
        'Σ'  : alfabeto,           # Alfabeto del autómata
        'δ'  : transiciones,       # Función / matriz de transición
        'q0' : estado_inicial,     # Estado inicial
        'F'  : estados_aceptacion  # Estados de aceptación
    }
    return afd


# ============================================================
# SECCIÓN 2: LECTURA SÍMBOLO A SÍMBOLO (sig_simb)
# ============================================================
# Esta función representa el concepto de sig_simb() descrito en
# el pseudocódigo. Se implementa como un generador de Python,
# que entrega un símbolo de la cadena en cada llamada.

def sig_simb(cadena):
    """
    Generador que entrega un símbolo a la vez de la cadena de entrada.
    Simula la función sig_simb() del pseudocódigo del curso.

    Parámetros:
        cadena (str): La cadena w que se desea analizar.

    Yields:
        str: El siguiente símbolo de la cadena.
    """
    for simbolo in cadena:
        yield simbolo   # Entrega el símbolo y pausa hasta la siguiente llamada


# ============================================================
# SECCIÓN 3: FUNCIÓN DE TRANSICIÓN δ(q, s)
# ============================================================
# Aplica la función de transición al estado actual con el símbolo leído.
# Esta es la operación central del AFD.

def delta(afd, estado_actual, simbolo):
    """
    Aplica la función de transición δ(q, s) del AFD.

    Parámetros:
        afd (dict)          : El autómata finito determinista.
        estado_actual (str) : El estado q en el que se encuentra el autómata.
        simbolo (str)       : El símbolo s leído de la cadena.

    Retorna:
        str  : El estado destino si la transición existe.
        None : Si la transición no está definida (símbolo inválido o estado muerto).
    """
    # Se accede a la tabla de transiciones δ[q][s]
    return afd['δ'].get(estado_actual, {}).get(simbolo, None)


# ============================================================
# SECCIÓN 4: ALGORITMO PRINCIPAL DE PROCESAMIENTO
# ============================================================
# Implementa el pseudocódigo dado en el enunciado:
#
#   q = q0
#   s = sig_simb()
#   while (no se alcance el fin de w):
#       q = δ(q, s)
#       s = sig_simb()
#   if (q ∈ F): "Cadena aceptada"
#   else:        "Cadena no aceptada"

def procesar_cadena(afd, cadena):
    """
    Procesa una cadena w con el AFD dado y determina si es aceptada.

    Implementa fielmente el pseudocódigo del curso:
        q = q0
        s = sig_simb()
        while (no fin de w):
            q = δ(q, s)
            s = sig_simb()
        if q ∈ F → ACEPTADA
        else     → NO ACEPTADA

    Además, muestra un registro detallado de TODAS las operaciones
    realizadas durante el procesamiento de la cadena.

    Parámetros:
        afd (dict)    : El autómata finito determinista.
        cadena (str)  : La cadena w a analizar.

    Retorna:
        bool: True si la cadena es aceptada, False en caso contrario.
    """
    # --- Paso 1: Inicializar el estado actual con el estado inicial q0 ---
    q = afd['q0']

    # Registro de operaciones: lista de tuplas (paso, estado_antes, simbolo, estado_despues)
    registro_operaciones = []

    print(f"\n{'='*65}")
    print(f"  PROCESANDO CADENA: '{cadena}'")
    print(f"{'='*65}")
    if cadena == "":
        print(f"  Cadena vacía (ε) — se evalúa directamente el estado inicial.")
    else:
        print(f"  Longitud de la cadena : {len(cadena)} símbolo(s)")
    print(f"  Estado inicial (q0)   : {q}")
    print(f"  Estados de aceptación : {sorted(afd['F'])}")
    print(f"{'='*65}")
    print(f"  {'Paso':<6} {'Cadena (símbolo actual subrayado)':<30} {'δ(q, s)':<25} {'Nuevo estado':<12}")
    print(f"  {'-'*6} {'-'*30} {'-'*25} {'-'*12}")

    # --- Paso 2: Obtener el generador de símbolos (sig_simb) ---
    lector = sig_simb(cadena)

    # --- Paso 3: Recorrer la cadena símbolo a símbolo ---
    paso = 0
    for i, s in enumerate(lector):   # Equivale al while (no fin de w) + s = sig_simb()
        paso += 1

        # Representación visual de la cadena con el símbolo actual entre corchetes
        cadena_visual = cadena[:i] + f"[{cadena[i]}]" + cadena[i+1:]

        # Verificar que el símbolo pertenece al alfabeto Σ
        if s not in afd['Σ']:
            print(f"  {paso:<6} {cadena_visual:<30} ERROR: '{s}' no está en Σ")
            print(f"{'='*65}")
            print(f"  ✘ ERROR: El símbolo '{s}' no pertenece al alfabeto {sorted(afd['Σ'])}")
            print(f"{'='*65}")
            return False

        # --- Aplicar la función de transición: q = δ(q, s) ---
        q_anterior  = q
        q_siguiente = delta(afd, q, s)

        # Registrar la operación
        registro_operaciones.append((paso, q_anterior, s, q_siguiente))

        # Mostrar fila de la operación
        transicion_str = f"δ({q_anterior}, '{s}') → {q_siguiente}"
        print(f"  {paso:<6} {cadena_visual:<30} {transicion_str:<25} {str(q_siguiente):<12}")

        # Si no existe transición definida, la cadena es rechazada
        if q_siguiente is None:
            print(f"{'='*65}")
            print(f"  ✘ ERROR: Transición no definida para δ({q_anterior}, '{s}').")
            print(f"  La cadena es rechazada en el paso {paso}.")
            print(f"{'='*65}")
            return False

        q = q_siguiente   # Actualizar el estado actual

    # --- Paso 4: Resumen de operaciones realizadas ---
    print(f"{'='*65}")
    print(f"  RESUMEN DE OPERACIONES ({len(registro_operaciones)} transición(es) aplicada(s)):")
    print(f"  {'Paso':<6} {'Estado anterior':<18} {'Símbolo':<10} {'Estado siguiente':<18} {'¿En F?'}")
    print(f"  {'-'*6} {'-'*18} {'-'*10} {'-'*18} {'-'*6}")
    for paso_r, q_ant, sim, q_sig in registro_operaciones:
        en_f = "✔" if q_sig in afd['F'] else "✘"
        print(f"  {paso_r:<6} {str(q_ant):<18} {repr(sim):<10} {str(q_sig):<18} {en_f}")
    print(f"{'='*65}")

    # --- Paso 5: Verificar si el estado final pertenece a F ---
    print(f"  Estado final alcanzado: {q}")
    if q in afd['F']:
        print(f"  ✔  Estado '{q}' SÍ pertenece a F = {sorted(afd['F'])}")
        print(f"{'='*65}")
        return True   # Cadena ACEPTADA
    else:
        print(f"  ✘  Estado '{q}' NO pertenece a F = {sorted(afd['F'])}")
        print(f"{'='*65}")
        return False  # Cadena NO ACEPTADA


# ============================================================
# SECCIÓN 5: VISUALIZACIÓN DEL AFD
# ============================================================
# Muestra en consola la tabla de transiciones del autómata de
# forma legible, útil para verificar la configuración.

def mostrar_afd(afd):
    """
    Imprime en consola la definición completa del AFD,
    incluyendo su tabla (matriz) de transiciones δ.

    Parámetros:
        afd (dict): El autómata finito determinista a mostrar.
    """
    print("\n" + "="*55)
    print("  DEFINICIÓN DEL AUTÓMATA FINITO DETERMINISTA (AFD)")
    print("="*55)
    print(f"  Estados Q           : {sorted(afd['Q'])}")
    print(f"  Alfabeto Σ          : {sorted(afd['Σ'])}")
    print(f"  Estado inicial q0   : {afd['q0']}")
    print(f"  Estados aceptación F: {sorted(afd['F'])}")

    # --- Tabla de transiciones ---
    print("\n  Tabla de transiciones δ:")
    simbolos = sorted(afd['Σ'])
    ancho = 12

    # Encabezado de columnas
    encabezado = f"  {'δ':<{ancho}}" + "".join(f"{s:^{ancho}}" for s in simbolos)
    print(encabezado)
    print("  " + "-" * (ancho * (len(simbolos) + 1)))

    # Filas de cada estado
    for estado in sorted(afd['Q']):
        marcador = " (q0)" if estado == afd['q0'] else ""
        marcador += " *"   if estado in afd['F']  else ""
        fila = f"  {estado + marcador:<{ancho}}"
        for s in simbolos:
            destino = afd['δ'].get(estado, {}).get(s, '-')
            fila += f"{destino:^{ancho}}"
        print(fila)

    print("  (* = estado de aceptación)")
    print("="*55)


# ============================================================
# SECCIÓN 6: GENERACIÓN ALEATORIA DE LA MATRIZ DE TRANSICIÓN
# ============================================================
# Para cada par (estado, símbolo) del producto Q × Σ se elige
# un estado destino al azar de Q, garantizando un AFD total.

def generar_transiciones_aleatorias(estados, alfabeto):
    """
    Genera aleatoriamente una tabla de transiciones δ completa.

    Parámetros:
        estados  (set) : Conjunto de estados Q.
        alfabeto (set) : Conjunto de símbolos Σ.

    Retorna:
        dict: Tabla { estado: { símbolo: estado_destino } }
    """
    estados_lista = sorted(estados)
    transiciones  = {}
    for q in estados_lista:
        transiciones[q] = {}
        for s in sorted(alfabeto):
            transiciones[q][s] = random.choice(estados_lista)
    return transiciones


# ============================================================
# SECCIÓN 7: PUNTO DE ENTRADA PRINCIPAL
# ============================================================
# El usuario define Q, Σ, q0 y F.
# La tabla de transiciones δ se genera automáticamente de forma aleatoria.

if __name__ == '__main__':
    print("+" + "="*54 + "+")
    print("|   IMPLEMENTACION DE UN AFD - Lenguajes y Automatas   |")
    print("+" + "="*54 + "+")

    print("\n" + "="*55)
    print("   DEFINE TU AFD")
    print("="*55)

    # --- Leer los estados Q ---
    entrada = input("\n  Estados separados por coma (ej: q0,q1,q2): ")
    estados = set(e.strip() for e in entrada.split(',') if e.strip())

    # --- Leer el alfabeto Σ ---
    entrada = input("  Simbolos del alfabeto separados por coma (ej: a,b): ")
    alfabeto = set(s.strip() for s in entrada.split(',') if s.strip())

    # --- Leer el estado inicial q0 ---
    while True:
        q0 = input(f"  Estado inicial (uno de {sorted(estados)}): ").strip()
        if q0 in estados:
            break
        print(f"  ** '{q0}' no pertenece a Q. Intenta de nuevo.")

    # --- Leer los estados de aceptación F ---
    while True:
        entrada = input(f"  Estados de aceptacion (subconjunto de {sorted(estados)}): ")
        F = set(e.strip() for e in entrada.split(',') if e.strip())
        if F.issubset(estados):
            break
        print(f"  ** Estos estados no pertenecen a Q: {F - estados}")

    # --- Generar la matriz de transiciones aleatoriamente ---
    print("\n  Generando matriz de transicion aleatoria...")
    transiciones = generar_transiciones_aleatorias(estados, alfabeto)

    # --- Crear y mostrar el AFD ---
    afd = crear_afd(estados, alfabeto, transiciones, q0, F)
    mostrar_afd(afd)

    # --- Analizar cadenas ---
    print("\n  Ingresa cadenas para analizar. Escribe 'salir' para terminar.")
    while True:
        w = input("\n  Cadena w: ").strip()
        if w.lower() == 'salir':
            break
        resultado = procesar_cadena(afd, w)
        print(f"  Resultado: {'✔ CADENA ACEPTADA' if resultado else '✘ CADENA NO ACEPTADA'}")

