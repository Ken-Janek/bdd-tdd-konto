# Kirjelda pangakontot.
class Konto:
    # Määra uue konto algseis.
    def __init__(self):
        # Alusta nullist.
        self._saldo = 0

    # Luba kliendil jääki küsida.
    def jaak(self):
        # Tagasta praegune saldo.
        return self._saldo

    # Võta vastu sissemakse.
    def sissemakse(self, summa):
        # Kontrolli tehingu summat.
        self._kontrolli_summa(summa)
        # Suurenda saldot makstud summa võrra.
        self._saldo += summa

    # Töötle väljamakset.
    def valjamakse(self, summa):
        # Kontrolli tehingu summat.
        self._kontrolli_summa(summa)
        # Kontrolli, kas kontol on piisavalt raha.
        if summa > self._saldo:
            # Peata tehing ja selgita põhjust.
            raise ValueError("Saldo ei kata")
        # Vähenda saldot väljamakse võrra.
        self._saldo -= summa

    # Kasuta mõlema tehingu jaoks sama kontrolli.
    def _kontrolli_summa(self, summa):
        # Luba ainult positiivseid täiseurosid.
        if type(summa) is not int or summa <= 0:
            # Peata tehing vigase summa korral.
            raise ValueError("Sisesta positiivne täisarv")
