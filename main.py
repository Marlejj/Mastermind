
import gra
import Losowanie
import wskazowki
kod = Losowanie.losuj_kod()

proby = 0

while True:
    cyfryGracz = gra.pobierz_dane()
    wynik = wskazowki.wskazowka(kod, cyfryGracz)
    print("Wynik:", wynik)

    proby += 1
    if wynik == "####":
        print("Gratulacje! Odgadles kod!")
        print("Liczba prob:", proby)
        break
