import requests

url = "https://httpbin.org/get"
# url = "https://uuboyscy.dev"

headers = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36"
}

# Request without headers
res = requests.get(url)
print("No headers:")
print(res.text)

print("=====")

# Request with headers
res = requests.get(url, headers=headers)
print("Headers:")
print(res.text)  # res.text returns a string, usually HTML
