# Impordi testide alusklass.
from unittest import TestCase
# Impordi konto klass.
from src.konto import Konto

# Koonda konto testid ühte klassi.
class KontoTest(TestCase):
    #     Kontrolli uue konto jääki.
    def test_uus_konto(self):
        #         Loo konto.
        konto = Konto()
        #         Kontrolli, et kontol pole raha.
        self.assertEqual(konto.jaak(), 0)
