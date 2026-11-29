import re

import requests
from bs4 import BeautifulSoup

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36"
}

def extract_article(article_url: str) -> str:
    res = requests.get(article_url, headers=HEADERS)
    soup = BeautifulSoup(res.text, "html.parser")
    main_contain_tag = soup.select_one('#main-content')
    # main_contain_tag.select_one("div").extract()
    for tag in main_contain_tag.select("div"):
        tag.extract()
    for tag in main_contain_tag.select("span"):
        tag.extract()

    return main_contain_tag.text


def clean_filename(filename: str) -> str:
    if not filename:
        print("Warning: Received an empty title!")
        return "default_file"

    # 1. Replace newlines, tabs, and multiple spaces with a single space
    cleaned = re.sub(r"\s+", " ", str(filename))

    # 2. Remove illegal characters
    cleaned = re.sub(r'[<>:"/\\|?*]', "", cleaned)

    # 3. Remove leading/trailing spaces and periods
    cleaned = cleaned.strip(" .")

    if not cleaned:
        print(f"Warning: Title became empty after cleaning. Raw title was: {repr(filename)}")
        return "default_file"

    return cleaned


if __name__ == "__main__":
    article_url = "https://www.ptt.cc/bbs/photo/M.1787222525.A.695.html"
    article_text = extract_article(article_url)
    print(article_text)






