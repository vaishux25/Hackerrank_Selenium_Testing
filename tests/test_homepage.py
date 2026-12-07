
from selenium.webdriver.support.ui import WebDriverWait


def test_homepage(driver):

    driver.get("https://www.hackerrank.com/")

    WebDriverWait(driver, 20).until(
        lambda d: d.title != ""
    )

    assert "HackerRank" in driver.title

    assert driver.current_url.startswith(
        "https://www.hackerrank.com"
    )

    print("HackerRank homepage test passed")

    driver.save_screenshot("hackerrank_homepage.png")
