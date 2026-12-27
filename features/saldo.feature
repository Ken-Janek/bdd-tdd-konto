Feature: Ebapiisav saldo
  Kliendina tahan ebaõnnestunud väljamakse korral teada põhjust.

  Scenario: Liiga suur väljamakse jätab jäägi muutmata
    Given kontol on 20 €
    When proovin välja võtta 30 €
    Then veateade on "Saldo ei kata"
    And konto jääk on 20 €
