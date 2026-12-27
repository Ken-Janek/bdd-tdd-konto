# Impordi sammude tähised.
from behave import given, when, then
# Impordi konto klass hiljem.

# Määra konto avamise samm.
@given("avan uue konto")
# Kirjelda konto avamist.
def ava_konto(context):
    # Märgi samm pooleliolevaks.
    raise NotImplementedError()

# Määra jäägi küsimise samm.
@when("küsin jääki")
# Kirjelda jäägi küsimist.
def kusi_jaaki(context):
    # Märgi samm pooleliolevaks.
    raise NotImplementedError()

# Loe sammust oodatud summa.
@then("vastus on {summa:d} €")
# Kirjelda vastuse kontrolli.
def kontrolli_vastust(context, summa):
    # Märgi samm pooleliolevaks.
    raise NotImplementedError()
