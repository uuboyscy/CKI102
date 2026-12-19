from pathlib import Path
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

from src.crawler_utils import clean_filename

SITE_URL = "https://www.newmobilelife.com/"
API_URL = urljoin(SITE_URL, "wp-json/csco/v1/more-posts")
PAGE_COUNT = 3
POSTS_PER_PAGE = 30
OUTPUT_DIR = Path("newmobilelife")
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/158.0.0.0 Safari/537.36"
    ),
    "Referer": SITE_URL,
}


def fetch_page_posts(session: requests.Session, page: int) -> list[tuple[str, str]]:
    response = session.post(
        API_URL,
        data={
            "action": "csco_ajax_load_more",
            "page": page,
            "posts_per_page": POSTS_PER_PAGE,
        },
        timeout=30,
    )
    response.raise_for_status()

    result = response.json()
    if not isinstance(result, dict) or not result.get("success"):
        raise ValueError(f"Unexpected response while loading listing page {page}")
    data = result.get("data")
    if not isinstance(data, dict):
        raise ValueError(f"Unexpected response while loading listing page {page}")

    soup = BeautifulSoup(data.get("content", ""), "html.parser")
    posts = []
    for article in soup.select("article"):
        link = article.select_one("h2 a, h3 a, .cs-entry__title a")
        if link is None or not link.get("href"):
            continue
        title = link.get_text(" ", strip=True)
        if title:
            posts.append((title, urljoin(SITE_URL, link["href"])))
    return posts


def fetch_article_text(session: requests.Session, article_url: str) -> str:
    response = session.get(article_url, timeout=30)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    content = soup.select_one(".entry-content")
    if content is None:
        raise ValueError(f"Could not find article content at {article_url}")

    for tag in content.select("script, style, noscript"):
        tag.decompose()
    return content.get_text("\n", strip=True)


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    seen_urls = set()
    with requests.Session() as session:
        session.headers.update(HEADERS)
        for page in range(1, PAGE_COUNT + 1):
            posts = fetch_page_posts(session, page)
            print(f"Page {page}: found {len(posts)} posts")

            for title, article_url in posts:
                if article_url in seen_urls:
                    continue
                seen_urls.add(article_url)

                article_text = fetch_article_text(session, article_url)
                file_path = OUTPUT_DIR / f"{clean_filename(title)}.txt"
                file_path.write_text(
                    f"{title}\n{article_url}\n\n{article_text}\n",
                    encoding="utf-8",
                )
                print(f"Saved: {file_path}")


if __name__ == "__main__":
    main()
