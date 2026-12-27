# Impordi programmi käivitamise vahend.
import subprocess
# Impordi Pythoni käivitaja asukoha leidmise vahend.
import sys
# Impordi testide alusklass.
from unittest import TestCase


# Koonda menüü testid.
class MenuuTest(TestCase):
    # Kontrolli tervet kasutuskorda.
    def test_menuu(self):
        # Käivita rakendus etteantud vastustega ja salvesta väljund.
        tulemus = subprocess.run([sys.executable, "main.py"], input="1\n20\n2\n30\n2\n5\n3\n0\n", text=True, capture_output=True, timeout=5)
        # Kontrolli edukat lõpetamist.
        self.assertEqual(tulemus.returncode, 0)
        # Kontrolli veateadet.
        self.assertIn("Saldo ei kata", tulemus.stdout)
        # Kontrolli lõppjääki.
        self.assertIn("Jääk on 15 EUR", tulemus.stdout)
