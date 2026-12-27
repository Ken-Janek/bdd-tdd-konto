Feature: Väljamakse
  Kliendina tahan kontolt raha välja võtta.

  Scenario: Kogu saldo saab välja võtta
    Given kontol on 20 €
    When võtan välja 20 €
    Then konto jääk on 0 €
