from behave import given, when, then
from selenium import webdriver
from selenium.webdriver.common.by import By

@given('The user opens the login page')
def step_open_login_page(context):
    context.driver = webdriver.Chrome()
    context.driver.implicitly_wait(10)
    context.driver.get("https://www.saucedemo.com/")

@when('The user enters username "{username}" and password "{password}"')
def step_enter_credentials(context, username, password):
    context.driver.find_element(By.ID, "user-name").send_keys(username)
    context.driver.find_element(By.ID, "password").send_keys(password)
    context.driver.find_element(By.ID, "login-button").click()

@then('The user should be redirected to the inventory dashboard')
def step_verify_dashboard(context):
    current_url = context.driver.current_url
    assert "inventory.html" in current_url
    context.driver.quit()

@then('An error message should be displayed containing "{error_text}"')
def step_verify_error_message(context, error_text):
    error_element = context.driver.find_element(By.XPATH, "//h3[@data-test='error']")
    assert error_text in error_element.text
    context.driver.quit()
