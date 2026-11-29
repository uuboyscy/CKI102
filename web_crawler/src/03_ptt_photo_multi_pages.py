from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

from crawler_utils import extract_article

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
        article_text = extract_article(article_url)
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
