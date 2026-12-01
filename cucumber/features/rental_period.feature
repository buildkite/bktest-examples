Feature: Kite rental periods
  Scenario: Tandem kites have a separate rental period
    Given tandem kite rentals are awaiting instructor approval

  Rule: Display kites stay in the rental hut
    Scenario: A display kite cannot be rented
      Then a display kite can be rented for 0 days
