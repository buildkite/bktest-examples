Feature: Library lending periods
  Scenario: Museum passes have a separate lending period
    Given museum pass lending is pending partner sign-off

  Rule: Reference copies stay in the library
    Scenario: A reference atlas cannot be checked out
      Then the reference copy can be borrowed for 0 days
