from pathlib import Path

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


WIKIPEDIA_URL = "https://en.wikipedia.org/wiki/Main_Page"
SEARCH_QUERY = "Taipei 101"
INTRO_SELECTOR = "#mw-content-text .mw-parser-output p:not(.mw-empty-elt)"


def main() -> None:
    screenshot_dir = Path(__file__).resolve().parents[1] / "screenshots"
    screenshot_dir.mkdir(parents=True, exist_ok=True)
    screenshot_path = screenshot_dir / "wikipedia_taipei_101.png"

    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, 15)

    try:
        driver.set_window_size(1280, 900)
        driver.get(WIKIPEDIA_URL)

        # Type a search term and submit it with the Enter key.
        search_box = wait.until(EC.element_to_be_clickable((By.ID, "searchInput")))
        search_box.send_keys(SEARCH_QUERY)
        search_box.send_keys(Keys.ENTER)

        wait.until(EC.visibility_of_element_located((By.ID, "firstHeading")))
        introduction = wait.until(
            lambda browser: next(
                (
                    paragraph
                    for paragraph in browser.find_elements(
                        By.CSS_SELECTOR, INTRO_SELECTOR
                    )
                    if paragraph.is_displayed() and paragraph.text.strip()
                ),
                False,
            )
        )

        # Scroll the article introduction into view before taking the screenshot.
        driver.execute_script(
            "arguments[0].scrollIntoView({block: 'start'}); window.scrollBy(0, 350);",
            introduction,
        )
        wait.until(lambda browser: browser.execute_script("return window.scrollY") > 0)

        if not driver.save_screenshot(str(screenshot_path)):
            raise RuntimeError(f"Could not save screenshot to {screenshot_path}")

        print(f"Article: {driver.title}")
        print(f"Screenshot saved to: {screenshot_path}")
    finally:
        driver.quit()


if __name__ == "__main__":
    main()