import requests
from bs4 import BeautifulSoup

url = "https://www.ptt.cc/bbs/photo/index.html"
headers = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36"
}

res = requests.get(url, headers=headers)
# print(res.text)
soup = BeautifulSoup(res.text)
# print(soup)

# <a id="logo" href="/bbs/">批踢踢實業坊</a>
logo = soup.select_one("#logo")
print("Tag object: ", logo)
print("Content in a tag: ", logo.text)
