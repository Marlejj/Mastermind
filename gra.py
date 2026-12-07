def pobierz_dane():
    cyfryGracz = input("Podaj 4 cyfry od 1 do 9: ")

    if len(cyfryGracz) != 4 or not cyfryGracz.isdigit():
        print("Musisz podać dokładnie 4 cyfry!")
        return pobierz_dane()

    cyfryGracz = [int(cyfra) for cyfra in cyfryGracz]

    if any(cyfra < 1 or cyfra > 9 for cyfra in cyfryGracz):
        print("Cyfry muszą być od 1 do 9!")
        return pobierz_dane()

    return cyfryGracz