# Impordi sammude tähised.
from behave import given, when, then
# Impordi konto klass.
from src.konto import Konto

# Määra konto avamise samm.
@given("avan uue konto")
# Kirjelda konto avamist.
def ava_konto(context):
    #     Loo stsenaariumi jaoks uus konto.
    context.konto = Konto()

# Määra jäägi küsimise samm.
@when("küsin jääki")
# Kirjelda jäägi küsimist.
def kusi_jaaki(context):
    #     Salvesta küsitud jääk.
    context.vastus = context.konto.jaak()

# Loe sammust oodatud summa.
@then("vastus on {summa:d} €")
# Kirjelda vastuse kontrolli.
def kontrolli_vastust(context, summa):
    #     Võrdle vastust oodatud summaga.
    assert context.vastus == summa

# Loe sissemakse summa.
@when("maksan sisse {summa:d} €")
# Kirjelda sissemakset.
def maksa_sisse(context, summa):
    #     Lisa raha kontole.
    context.konto.sissemakse(summa)

# Loe oodatud jääk.
@then("konto jääk on {summa:d} €")
# Kirjelda jäägi kontrolli.
def kontrolli_jaaki(context, summa):
    #     Kontrolli konto tegelikku jääki.
    assert context.konto.jaak() == summa

# Loe algsaldo.
@given("kontol on {summa:d} €")
# Valmista ette rahaga konto.
def loo_rahaga_konto(context, summa):
    #     Ava konto.
    ava_konto(context)
    #     Kanna algsumma kontole.
    context.konto.sissemakse(summa)

# Loe väljamakse summa.
@when("võtan välja {summa:d} €")
# Kirjelda väljamakset.
def vota_valja(context, summa):
    #     Võta raha kontolt välja.
    context.konto.valjamakse(summa)

# Loe soovitud väljamakse.
@when("proovin välja võtta {summa:d} €")
# Kirjelda väljamakse katset.
def proovi_valjamakset(context, summa):
    #     Alusta ilma veateateta.
    context.viga = None
    #     Proovi raha välja võtta.
    try:
        #         Kutsu välja konto meetod.
        context.konto.valjamakse(summa)
    #     Püüa kinni tehingu viga.
    except ValueError as viga:
        #         Jäta teade kontrollimiseks meelde.
        context.viga = str(viga)

# Loe oodatud veateade.
@then('veateade on "{teade}"')
# Kirjelda veateate kontrolli.
def kontrolli_viga(context, teade):
    #     Võrdle veateateid.
    assert context.viga == teade
