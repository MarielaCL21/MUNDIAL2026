#elo.py
import random
import math

def probabilidad(eloA, eloB, sorpresa=50):
    eloA += random.randint(-sorpresa, sorpresa)
    eloB += random.randint(-sorpresa, sorpresa)

    return 1 / (1 + 10 ** ((eloB - eloA) / 400))