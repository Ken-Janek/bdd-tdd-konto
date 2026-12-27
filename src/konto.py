# Kirjelda pangakontot.
class Konto:
    #     Määra uue konto algseis.
    def __init__(self):
        #         Alusta nullist.
        self._saldo = 0

    #     Luba kliendil jääki küsida.
    def jaak(self):
        #         Tagasta praegune saldo.
        return self._saldo

    #     Võta vastu sissemakse.
    def sissemakse(self, summa):
        #         Suurenda saldot makstud summa võrra.
        self._saldo += summa

    #     Töötle väljamakset.
    def valjamakse(self, summa):
        #         Vähenda saldot väljamakse võrra.
        self._saldo -= summa
