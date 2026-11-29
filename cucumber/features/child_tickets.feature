Feature: Child tickets

  Rule: Children under eighteen pay less than adults

    Scenario: admits a four-year-old without charge
      When a visitor aged 4 buys a ticket
      Then the ticket costs 0 dollars

    Scenario: charges the child rate starting at age five
      When a visitor aged 5 buys a ticket
      Then the ticket costs 8 dollars

    Scenario: discounts tickets for school groups
      Given school group pricing is not available yet
