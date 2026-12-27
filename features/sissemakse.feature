Feature: Sissemakse
  Kliendina tahan kontole raha lisada.

  Scenario: Kaks sissemakset liituvad
    Given avan uue konto
    When maksan sisse 20 €
    And maksan sisse 30 €
    Then konto jääk on 50 €
