# Mini-konto

Ühe kasutaja pangakonto harjutus Python 3.12 jaoks. Iga käivitus loob mällu uue konto. Sulgemisel andmed kaovad. Kasutan täiseurosid, et vältida ujukomaarvude ümardusvigu.

## Esmane seadistus Windowsi PowerShellis

Ava terminal projekti kaustas. Vajad Python 3.12 ja esimesel paigaldusel internetti.

~~~powershell
# Loo virtuaalkeskkond.
python -m venv .venv
# Paigalda käitumistestide tööriist.
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
~~~

## Käivitamine projekti kaustas

~~~powershell
# Ava rakendus.
.\.venv\Scripts\python.exe main.py
# Käivita pärast menüüst väljumist üksustestid ja menüü test.
.\.venv\Scripts\python.exe -m unittest -v
# Käivita kõik käitumistestid.
.\.venv\Scripts\python.exe -m behave
# Kontrolli eraldi ebaõnnestunud väljamakset.
.\.venv\Scripts\python.exe -m behave features/saldo.feature
~~~

Vali 1 ja sisesta 20. Vali 2 ja sisesta 30. Näed teadet „Saldo ei kata“. Vali 3 ja kontrolli, et alles on 20 EUR. Välju valikuga 0.

## Kuidas lahendus töötab

- main.py loeb sisendit ja kuvab teated. src/konto.py kontrollib summat enne saldo muutmist. Null, negatiivsed summad ja murdarvud ei sobi.
- Iga kasutuslugu on eraldi failis kaustas features. Given määrab algseisu, When teeb toimingu ja Then kontrollib tulemust. And lisab samale etapile kontrolli või tegevuse.
- Behave seob laused failis features/steps/konto.py olevate funktsioonidega. Iga stsenaarium saab oma konto. Sammud kasutavad samu avalikke meetodeid nagu menüü.
- tests/test_konto.py kontrollib klassi eraldi ja tests/test_menuu.py käivitab terve programmi. GitHub Actions käivitab mõlemad testikomplektid iga push’i ja pull request’i korral.

## Arenduskäik

Vaata ajalugu käsuga `git log --oneline --reverse`. RED tähistab ebaõnnestuvat testi ja GREEN selle läbivat lahendust. Näiteks liiga suure väljamakse test ebaõnnestus, sest saldo võis minna miinusesse. Lisatud kontroll peatab tehingu enne lahutamist. REFACTOR etapis viisin korduva summa kontrolli ühte meetodisse ja käivitasin testid uuesti.
