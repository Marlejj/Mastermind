#funkcja porownania
def wskazowka(cyfryKomputer, cyfryGracz):
    wynik = ''

    for i in range(len(cyfryKomputer)):
        if cyfryGracz[i] == cyfryKomputer[i]:   #dobra cyfra
            wynik += '#'
        elif cyfryGracz[i] in cyfryKomputer:    #zle miejsce
            wynik += '*'
        else:                                   #zla cyfra
            wynik += 'X'
    return wynik

#testowe wartosci
komputer = '1234'
gracz = '1402'

print(wskazowka(komputer, gracz))
