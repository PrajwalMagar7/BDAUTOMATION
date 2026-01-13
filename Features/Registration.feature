Feature: Verifying registration functionality

    @sanity @critical
    Scenario: Registration with valid data
    Given User is on Registration Page
    When User enters firstname
    And User enters lastname
    And User enters month
    And User enters day
    And User enters year
    And User click gender
    And User enters email
    And User enters password
    And User click on Signup button
    Then User should be registrated successfully

    @smoke @critical
    Scenario: Registraion with dupicate email data
    Given User is on Registration Page
    When User enters firstname
    And User enters lastname
    And User enters month
    And User enters day
    And User enters year
    And User click gender
    And User enters email
    And User enters password
    And User click on Signup button
    Then User should not be registrated successfully

