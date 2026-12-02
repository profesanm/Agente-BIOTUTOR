"""
Deliberación probabilística acotada, sin acceso al estudiante latente.

Este módulo implementa el algoritmo Expectimax para seleccionar
la intervención pedagógica de mayor utilidad esperada.

El agente utiliza únicamente la información observable almacenada
en su estado interno y no accede al conocimiento real o latente
del estudiante simulado.
"""

# Permite almacenar y reutilizar resultados de cálculos anteriores
# mediante la técnica de memoización.
from functools import lru_cache

# Convierte objetos dataclass en diccionarios para facilitar
# el almacenamiento de estados, acciones y trazas en formato JSON.
from dataclasses import asdict

# Importación de los componentes del motor del agente.
from .motor import (
    acciones,       # Genera las acciones admisibles.
    transicion,     # Calcula un estado sucesor.
    heuristica,     # Evalúa la utilidad de un estado.
    meta,           # Comprueba si se alcanzó el objetivo.
    NODOS,          # Conjunto ordenado de conceptos fisiológicos.
    resultados      # Obtiene las posibles respuestas.
)

# Banco de preguntas e intervenciones pedagógicas.
from .conocimiento import BANCO


# ==========================================================
# 1. MODELO PROBABILÍSTICO DEL ESTUDIANTE
# ==========================================================

def probabilidades(s, a):

    # s: estado interno actual del agente.
    # a: acción pedagógica que se desea evaluar.

    # Obtiene la posición del concepto asociado a la acción.
    i = NODOS.index(a.nodo)

    # Recupera la evidencia acumulada y la racha de errores
    # correspondientes al concepto evaluado.
    e = s.evidencia[i]
    r = s.rachas_error[i]

    # Estima la probabilidad base de una respuesta correcta.
    # Los valores (2,2) son pseudoconteos heurísticos.
    # Sin evidencia ni errores, la probabilidad inicial es 0.50.
    p = (2 + e) / (4 + e + r)

    # Ajusta la probabilidad según el tipo de intervención.
    # Una pista, un refuerzo o un ejemplo proporcionan
    # diferentes niveles de apoyo pedagógico.
    #
    # La probabilidad se limita al intervalo [0.15, 0.95]
    # para evitar estimaciones extremas de certeza.

    p = max(
        .15,
        min(
            .95,
            p + {
                'pregunta': 0,
                'pista': .10,
                'refuerzo': .15,
                'ejemplo': .20
            }[a.tipo]
        )
    )

    # Recupera las alternativas del ítem pedagógico
    # correspondiente al concepto y al índice de la acción.
    opciones = BANCO[a.nodo][a.indice]['opciones']

    # Asigna la probabilidad p a la respuesta correcta.
    # Distribuye la probabilidad restante (1-p)
    # uniformemente entre las respuestas incorrectas.
    #
    # Devuelve un diccionario con las probabilidades
    # de las alternativas A, B, C y D.

    return {
        o['letra']: p if o['es_correcta']
        else (1-p)/(len(opciones)-1)
        for o in opciones
    }


# ==========================================================
# 2. PLANIFICADOR EXPECTIMAX
# ==========================================================

def planificar_expectimax(s, profundidad=3):

    # s: estado interno desde el cual comienza la búsqueda.
    # profundidad: máximo número de intervenciones
    # futuras que el agente puede anticipar.

    # Verifica que la profundidad solicitada sea válida.
    if profundidad < 1:
        raise ValueError('Profundidad positiva requerida')

    # Inicializa el contador de visitas de la búsqueda.
    visitas = 0

    # ======================================================
    # 3. FUNCIÓN RECURSIVA DE EVALUACIÓN
    # ======================================================

    # La memoización almacena los resultados calculados
    # para cada combinación de estado y profundidad.
    # Si se repite una combinación, reutiliza su resultado.
    @lru_cache(None)
    def valor(st, d):

        # st: estado hipotético que se está evaluando.
        # d: profundidad restante de búsqueda.

        # Permite modificar el contador definido
        # en la función planificar_expectimax.
        nonlocal visitas

        # Incrementa el contador por cada evaluación
        # de estado que no fue recuperada de la caché.
        visitas += 1

        # Obtiene las acciones pedagógicas admisibles
        # según las restricciones del estado actual.
        disponibles = acciones(st)

        # ==================================================
        # 4. CONDICIONES DE TERMINACIÓN
        # ==================================================

        # La expansión de esta rama termina cuando:
        # - Se alcanza el límite de profundidad.
        # - Se cumple la meta pedagógica.
        # - No existen acciones admisibles.

        if d == 0 or meta(st) or not disponibles:

            # Evalúa el estado mediante la función heurística.
            # También registra el motivo del término de la rama
            # y una representación del estado evaluado.

            return float(heuristica(st)), {
                'terminal': 'meta' if meta(st) else 'corte',
                'estado': asdict(st)
            }

        # Almacena las acciones candidatas y sus evaluaciones.
        alternativas = []

        # ==================================================
        # 5. EXPLORACIÓN DE ACCIONES ADMISIBLES
        # ==================================================

        for a in disponibles:

            # Incrementa el contador por cada acción evaluada,
            # correspondiente a un nodo de azar.
            visitas += 1

            # Calcula las probabilidades de las posibles
            # respuestas del estudiante para esta acción.
            ps = probabilidades(st, a)

            # Genera los estados sucesores hipotéticos.
            #
            # Para cada respuesta posible:
            # 1. Aplica el modelo de transición.
            # 2. Obtiene un nuevo estado hipotético.
            # 3. Evalúa recursivamente ese estado.
            # 4. Reduce la profundidad restante en una unidad.
            #
            # Estas transiciones no se ejecutan realmente
            # sobre el estudiante.

            hijos = {
                r: valor(transicion(st, a, r), d-1)
                for r in resultados(a)
            }

            # ==============================================
            # 6. COSTO DE LA INTERVENCIÓN PEDAGÓGICA
            # ==============================================

            # Cada tipo de intervención tiene un costo interno.
            #
            # Pregunta: 0.00
            # Pista:    0.05
            # Refuerzo: 0.10
            # Ejemplo:  0.15
            #
            # Este costo penaliza la utilidad esperada,
            # no corresponde al presupuesto de interacciones.

            costo = .05 * {
                'pregunta': 0,
                'pista': 1,
                'refuerzo': 2,
                'ejemplo': 3
            }[a.tipo]

            # ==============================================
            # 7. NODO DE AZAR: ESPERANZA MATEMÁTICA
            # ==============================================

            # Calcula la utilidad esperada de la acción.
            #
            # Multiplica la probabilidad de cada respuesta
            # por el valor de su estado sucesor.
            #
            # Suma los resultados y resta el costo
            # asociado a la intervención pedagógica.

            u = sum(
                ps[r] * hijos[r][0]
                for r in hijos
            ) - costo

            # Almacena la utilidad, la acción, las probabilidades
            # y las ramas hipotéticas correspondientes.
            alternativas.append((u, a, ps, hijos))

        # ==================================================
        # 8. NODO MAX: SELECCIÓN DE LA MEJOR ACCIÓN
        # ==================================================

        # Compara las utilidades esperadas de todas las
        # acciones admisibles y selecciona la de mayor valor.
        #
        # x[0] corresponde a la utilidad esperada.

        u, a, ps, hijos = max(
            alternativas,
            key=lambda x: x[0]
        )

        # Devuelve el valor máximo y la información
        # necesaria para explicar la decisión.
        #
        # Se registran:
        # - La acción seleccionada.
        # - Las probabilidades de respuesta.
        # - Las ramas de la acción seleccionada.
        # - Las utilidades de todas las acciones candidatas.

        return u, {
            'accion': asdict(a),
            'probabilidades': ps,
            'ramas': {
                r: v[1]
                for r, v in hijos.items()
            },
            'alternativas': [
                {
                    'accion': asdict(x[1]),
                    'utilidad': x[0]
                }
                for x in alternativas
            ]
        }

    # ======================================================
    # 9. INICIO DE LA BÚSQUEDA
    # ======================================================

    # La profundidad efectiva no puede superar el
    # presupuesto de intervenciones restante.
    #
    # Por ejemplo, si profundidad = 3 y presupuesto = 2,
    # solamente se anticipan dos intervenciones.

    u, plan = valor(
        s,
        max(0, min(profundidad, s.presupuesto))
    )

    # ======================================================
    # 10. RESULTADO FINAL DE LA DELIBERACIÓN
    # ======================================================

    # Devuelve el plan seleccionado y los indicadores
    # que permiten analizar y explicar la decisión.

    return {
        'plan': plan,
        'utilidad_esperada': u,
        'nodos_explorados': visitas,
        'profundidad': profundidad,
        'justificacion':
            'Expectimax: maximización de utilidad esperada '
            'con probabilidades heurísticas observables.'
    }