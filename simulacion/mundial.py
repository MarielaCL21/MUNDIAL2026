import random
from datos.equipos import equipos
from simulacion.elo import probabilidad


def jugar_partido(a, b, sorpresa=50):
    p = probabilidad(equipos[a], equipos[b], sorpresa)
    return a if random.random() < p else b


def jugar_partido_detallado(a, b, sorpresa=50):
    """Partido con goles + ganador"""
    p = probabilidad(equipos[a], equipos[b], sorpresa)

    goles_a = random.randint(0, 4)
    goles_b = random.randint(0, 4)

    # ventaja por probabilidad
    if random.random() < p:
        goles_a += 1
    else:
        goles_b += 1

    # empate
    if goles_a == goles_b:
        if random.random() < 0.5:
            goles_a += 1
        else:
            goles_b += 1

    ganador = a if goles_a > goles_b else b

    return {
        "a": a,
        "b": b,
        "goles_a": goles_a,
        "goles_b": goles_b,
        "ganador": ganador
    }


def simular_ronda(equipos_list, sorpresa=50):
    """Devuelve siguiente ronda + partidos"""
    siguiente = []
    partidos = []

    for i in range(0, len(equipos_list), 2):
        if i + 1 < len(equipos_list):

            a = equipos_list[i]
            b = equipos_list[i + 1]

            partido = jugar_partido_detallado(a, b, sorpresa)

            partidos.append(partido)
            siguiente.append(partido["ganador"])

    return siguiente, partidos


def jugar_torneo(equipos_list, sorpresa=50):
    """TORNEO COMPLETO (una sola lógica para TODO)"""

    rondas = []
    actual = list(equipos_list)

    while len(actual) > 1:
        actual, partidos = simular_ronda(actual, sorpresa)
        rondas.append(partidos)

    return actual[0], rondas