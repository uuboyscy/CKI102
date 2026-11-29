import json
from pathlib import Path

import requests
from bs4 import BeautifulSoup

headers = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36"
}

url = "https://www.thsrc.com.tw/TimeTable/Search"
payload = { "SearchType": "S", "Lang": "TW", "StartStation": "NanGang", "EndStation": "ZuoYing", "OutWardSearchDate": "2026/11/29", "OutWardSearchTime": "12:00", "ReturnSearchDate": "2026/11/29", "ReturnSearchTime": "12:00", "DiscountType": "" }
res = requests.post(url, data=payload, headers=headers)
print(res.json())

file_path = Path("thsrc_api.json")
file_path.write_text(res.text, encoding="utf-8")

# 1. Read the JSON file 
file_path = Path("thsrc_api.json")
raw_data = json.loads(file_path.read_text(encoding="utf-8"))
# 2. Navigate to the list of trains
trains = raw_data["data"]["DepartureTable"]["TrainItem"] 
# 3. Extract and print the details for each train 
for train in trains: 
    train_no = train["TrainNumber"]
    departure = train["DepartureTime"]
    arrival = train["DestinationTime"]
    print(f"Train {train_no}: {departure} -> {arrival}")