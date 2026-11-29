from pathlib import Path
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

from crawler_utils import clean_filename, extract_article

url = "https://www.ptt.cc/bbs/photo/index.html"
headers = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36"
}

for _ in range(5):
    res = requests.get(url, headers=headers)
    soup = BeautifulSoup(res.text, "html.parser")

    title_tags = soup.select("div.title")  # it returns a list of tag with class=title
    for title_tag in title_tags:
        title = title_tag.text
        article_url = urljoin(url, title_tag.a.get("href"))

        # 1. Define and create the output folder
        output_folder = Path("ptt_photo")
        output_folder.mkdir(parents=True, exist_ok=True)

        # --- Inside your loop ---
        article_text = extract_article(article_url)
        file_name = clean_filename(title)

        # 2. Combine the folder and filename (adding .txt extension)
        file_path = output_folder / f"{file_name}.txt"

        # 3. Save the text using UTF-8 (important for Traditional Chinese characters)
        file_path.write_text(article_text, encoding="utf-8")
        print(title)
        print(article_url)
        print("===")

    # url = urljoin(
    #     url, soup.select('a[class="btn wide"]')[1].get("href")
    # )
    # url = "https://www.ptt.cc/bbs/photo/index.html"
    # url = "https://www.ptt.cc"
    # last_page_url = "/bbs/photo/index1097.html"
    # url = url + last_page_url
    url = urljoin(
        url, soup.find('a', string="‹ 上頁").get("href")
    )
    print(url)
