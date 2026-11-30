Feature: Library lending periods
  Rule: Reference copies stay in the library
    Scenario: A reference atlas cannot be checked out
      Then the reference copy can be borrowed for 0 days

    Scenario: Museum passes have a separate lending period
      Given museum pass lending is disabled until partner sign-off
      Then the reference copy can be borrowed for 7 days
