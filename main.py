# Impordi pangakonto.
from src.konto import Konto

# Ava kasutajale uus konto.
konto = Konto()

# Näita menüüd kuni väljumiseni.
while True:
    # Kuva võimalikud tegevused.
    print("1 Sissemakse | 2 Väljamakse | 3 Jääk | 0 Lõpeta")
    # Küsi tegevuse numbrit.
    valik = input("Valik: ")
    # Kontrolli väljumissoovi.
    if valik == "0":
        # Lõpeta programm.
        break
    # Kontrolli jäägi küsimist.
    if valik == "3":
        # Näita jääki eurodes.
        print("Jääk on", konto.jaak(), "EUR")
        # Ava menüü uuesti.
        continue
    # Tuvasta tundmatu valik.
    if valik not in ("1", "2"):
        # Selgita lubatud valikuid.
        print("Vali 0, 1, 2 või 3")
        # Küsi valikut uuesti.
        continue
    # Proovi lugeda summat.
    try:
        # Muuda sisend täisarvuks.
        summa = int(input("Summa eurodes: "))
    # Tuvasta sobimatu sisend.
    except ValueError:
        # Selgita oodatud vormingut.
        print("Sisesta positiivne täisarv")
        # Mine tagasi menüüsse.
        continue
    # Proovi teha valitud tehingut.
    try:
        # Kontrolli sissemakse valikut.
        if valik == "1":
            # Lisa raha.
            konto.sissemakse(summa)
        # Ülejäänud valik on väljamakse.
        else:
            # Võta raha välja.
            konto.valjamakse(summa)
        # Kinnita edukat tehingut.
        print("Tehing tehtud")
    # Tuvasta konto tagastatud viga.
    except ValueError as viga:
        # Näita vea põhjust.
        print(viga)
