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

    #     Kontrolli järjestikuseid sissemakseid.
    def test_sissemaksed(self):
        #         Loo konto.
        konto = Konto()
        #         Lisa 20 eurot.
        konto.sissemakse(20)
        #         Lisa veel 30 eurot.
        konto.sissemakse(30)
        #         Kontrolli kogusummat.
        self.assertEqual(konto.jaak(), 50)

    #     Kontrolli osalist väljamakset.
    def test_valjamakse(self):
        #         Loo konto.
        konto = Konto()
        #         Lisa 50 eurot.
        konto.sissemakse(50)
        #         Võta välja 20 eurot.
        konto.valjamakse(20)
        #         Kontrolli allesjäänud raha.
        self.assertEqual(konto.jaak(), 30)

    #     Kontrolli liiga suurt väljamakset.
    def test_saldo_ei_kata(self):
        #         Loo konto.
        konto = Konto()
        #         Lisa 20 eurot.
        konto.sissemakse(20)
        #         Oota kindla sõnumiga viga.
        with self.assertRaisesRegex(ValueError, "^Saldo ei kata$"):
            #             Proovi võtta välja 30 eurot.
            konto.valjamakse(30)
        #         Kontrolli, et raha jäi kontole.
        self.assertEqual(konto.jaak(), 20)

    # Kontrolli mõlema tehingu keelatud summasid.
    def test_vigane_summa(self):
        # Loo konto.
        konto = Konto()
        # Kontrolli mõlemat tehingut.
        for tehing in (konto.sissemakse, konto.valjamakse):
            # Proovi nulli, negatiivset summat ja murdarvu.
            for summa in (0, -1, 1.5):
                # Oota vigase summa teadet.
                with self.assertRaisesRegex(ValueError, "Sisesta positiivne täisarv"):
                    # Proovi vigast tehingut.
                    tehing(summa)
                # Kontrolli, et saldo ei muutunud.
                self.assertEqual(konto.jaak(), 0)
