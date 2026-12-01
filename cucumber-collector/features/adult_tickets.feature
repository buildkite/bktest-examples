Feature: Adult kite festival admission

  Scenario: still charges the child rate at seventeen
    When a visitor aged 17 buys a festival ticket
    Then the ticket costs 8 dollars

  Scenario: charges full price starting at age eighteen
    When a visitor aged 18 buys a festival ticket
    Then the ticket costs 12 dollars
