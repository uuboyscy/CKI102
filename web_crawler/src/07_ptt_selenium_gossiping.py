import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

PTT_INDEX_URL = "https://www.ptt.cc/bbs/index.html"
GOSSIPING_LINK = "a[href='/bbs/Gossiping/index.html']"
ARTICLE_SELECTOR = "div.r-ent"
AGE_CONFIRM_SELECTOR = "button[name='yes'], input[name='yes']"


def main() -> None:
    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, 10)

    try:
        driver.get(PTT_INDEX_URL)
        wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, GOSSIPING_LINK))).click()

        wait.until(
            EC.any_of(
                EC.presence_of_element_located((By.CSS_SELECTOR, AGE_CONFIRM_SELECTOR)),
                EC.presence_of_element_located((By.CSS_SELECTOR, ARTICLE_SELECTOR)),
            )
        )

        age_confirmation = driver.find_elements(
            By.CSS_SELECTOR, AGE_CONFIRM_SELECTOR
        )
        if age_confirmation:
            wait.until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, AGE_CONFIRM_SELECTOR))
            ).click()

        wait.until(
            lambda browser: "/bbs/Gossiping/" in browser.current_url
            and browser.find_elements(By.CSS_SELECTOR, ARTICLE_SELECTOR)
        )

        print(f"已進入八卦版：{driver.current_url}")
        for article in driver.find_elements(By.CSS_SELECTOR, ARTICLE_SELECTOR):
            links = article.find_elements(By.CSS_SELECTOR, "div.title a")
            if links:
                print(f"{links[0].text}\t{links[0].get_attribute('href')}")
    finally:
        time.sleep(5)
        driver.quit()


if __name__ == "__main__":
    main()