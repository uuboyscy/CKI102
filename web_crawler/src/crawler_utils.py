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
    # Remove characters that are illegal on Windows, Mac, and Linux
    cleaned = re.sub(r'[<>:"/\\|?*]', "", filename)
    # Remove trailing spaces or periods (not allowed on Windows)
    cleaned = cleaned.strip(" .")
    return cleaned or "default_file"


if __name__ == "__main__":
    article_url = "https://www.ptt.cc/bbs/photo/M.1787222525.A.695.html"
    article_text = extract_article(article_url)
    print(article_text)






