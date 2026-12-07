
import time

def test_homepage_load_time(driver):
    start_time = time.time()

    driver.get("https://www.hackerrank.com/")

    end_time = time.time()

    load_time = end_time - start_time

    print(f"Homepage load time: {load_time:.2f} seconds")

    assert load_time < 15, "Homepage is taking too long to load"
