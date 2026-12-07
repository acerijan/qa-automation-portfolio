
Feature: Login
  As a shopper I want to log in so I can buy products

  Scenario: Successful login
    Given I am on the login page
    When I log in as "standard_user" with password "secret_sauce"
    Then I should see the products page

  Scenario: Locked-out user cannot log in
    Given I am on the login page
    When I log in as "locked_out_user" with password "secret_sauce"
    Then I should see the error "Sorry, this user has been locked out"
