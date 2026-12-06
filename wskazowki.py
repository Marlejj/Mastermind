#funkcja porownania
def wskazowka(tekstKomputer, tekstGracz):
    wynik = ''

    for i in range(len(tekstKomputer)):
        if tekstGracz[i] == tekstKomputer[i]:   #dobra cyfra
            wynik += '#'
        elif tekstGracz[i] in tekstKomputer:    #zle miejsce
            wynik += '*'
        else:                                   #zla cyfra
            wynik += 'X'
    return wynik

#testowe wartosci
tekstKomputer = '1234'
tekstGracz = '1402'

print(wskazowka(tekstKomputer, tekstGracz))
