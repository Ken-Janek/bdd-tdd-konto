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
