Feature: Jäägi vaatamine
  Kliendina tahan teada, kui palju raha mul kontol on.

  Scenario: Uue konto jääk on null
    Given avan uue konto
    When küsin jääki
    Then vastus on 0 €
