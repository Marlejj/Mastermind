import random

def losuj_kod():
    kod = []

    for i in range(4):
        kod.append(random.randint(1, 9))

    return kod