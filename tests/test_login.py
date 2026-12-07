
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_login_page_loads(driver):

    driver.get("https://www.hackerrank.com/auth/login")

    password = WebDriverWait(driver, 20).until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, "input[type='password']")
        )
    )

    assert password.is_displayed()

    print("Login page loaded successfully")


def test_login_form_fields(driver):

    driver.get("https://www.hackerrank.com/auth/login")

    wait = WebDriverWait(driver, 20)

    username = wait.until(
        EC.visibility_of_element_located(
            (By.XPATH, "//input[@type='text' or @type='email']")
        )
    )

    password = wait.until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, "input[type='password']")
        )
    )

    assert username.is_displayed()
    assert password.is_displayed()

    print("Username and password fields are visible")
