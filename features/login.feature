Feature: User Account Authentication

  Scenario: Successful login with valid credentials
    Given The user opens the login page
    When The user enters username "standard_user" and password "secret_sauce"
    Then The user should be redirected to the inventory dashboard

  Scenario: Unsuccessful login with invalid credentials
    Given The user opens the login page
    When The user enters username "invalid_user" and password "wrong_password"
    Then An error message should be displayed containing "Username and password do not match"
