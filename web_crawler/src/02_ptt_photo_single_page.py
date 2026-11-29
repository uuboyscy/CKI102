from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

url = "https://www.ptt.cc/bbs/photo/index.html"
headers = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36"
}

res = requests.get(url, headers=headers)
# print(res.text)
soup = BeautifulSoup(res.text, "html.parser")
# print(soup)

# <a id="logo" href="/bbs/">批踢踢實業坊</a>
logo = soup.select_one("#logo")
print("Tag object: ", logo)
print("Content in a tag: ", logo.text)

# <div class="title">
# 				<a href="/bbs/photo/M.1782236644.A.997.html">[心得] 誤入深坑</a>
# 			</div>
title_tags = soup.select("div.title")  # it returns a list of tag with class=title
for title_tag in title_tags:
    title = title_tag.text
    article_url = urljoin(url, title_tag.a.get("href"))
    print(title)
    print(article_url)
    # print(title_tag)
    print("===")
