
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


def test_dashboard_loads(driver):
    driver.get("https://www.hackerrank.com/dashboard")

    wait = WebDriverWait(driver, 20)

    wait.until(
        EC.presence_of_element_located((By.TAG_NAME, "body"))
    )

    assert driver.current_url.startswith("https://www.hackerrank.com")

    print("Dashboard page loaded successfully")
