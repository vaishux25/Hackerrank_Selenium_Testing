
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


def test_login_navigation(driver):

    driver.get("https://www.hackerrank.com/")

    login = WebDriverWait(driver, 20).until(
        EC.element_to_be_clickable(
            (By.XPATH, "//*[contains(translate(text(),'LOGIN','login'),'login')]")
        )
    )

    login.click()

    WebDriverWait(driver, 20).until(
        lambda d: "login" in d.current_url.lower()
    )

    assert "login" in driver.current_url.lower()

    print("Login navigation test passed")

    driver.save_screenshot("hackerrank_login.png")
