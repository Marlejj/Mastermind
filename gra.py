from Losowanie import losuj_kod
from wskazowki import wskazowka


def gra():
    kodKomputera = losuj_kod()
    liczbaProb = 10

    print("Witaj w grze mastermind!")
    print("Odgadnij 4 cyfry od 1 do 9.")
    print("Masz 10 prób.")

    print("# -dobra cyfra na dobrym miejscu")
    print("* -dobra cyfra na złym miejscu")
    print("X -złej cyfry nie ma w kodzie")

    for i in range(liczbaProb):
        print("\nPróba", i + 1)

        cyfryGracz = input("Podaj 4 cyfry: ")

        if len(cyfryGracz) != 4 or not cyfryGracz.isdigit():
            print("Musisz podać dokładnie 4 cyfry!")
            continue

        cyfryGracz = [int(cyfra) for cyfra in cyfryGracz]

        if any(cyfra < 1 or cyfra > 9 for cyfra in cyfryGracz):
            print("Cyfry muszą być od 1 do 9!")
            continue

        wynik = wskazowka(kodKomputera, cyfryGracz)

        print("Wskazówki:", wynik)

        if cyfryGracz == kodKomputera:
            print("Gratulacje! Odgadłeś kod!")
            break

    else:
        print("Koniec gry! Nie udało się odgadnąć kodu.")
        print("Poprawny kod to:", kodKomputera)


if __name__ == "__main__":
    gra()