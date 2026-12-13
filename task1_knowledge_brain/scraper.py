
import json
import time
import requests
import xml.etree.ElementTree as ET

from pathlib import Path
from bs4 import BeautifulSoup
from urllib.parse import urljoin


# Website details
SITEMAP_URL = "https://support.brilliantdirectories.com/support/sitemap.xml"

HEADERS = {
    "User-Agent": "AI-Tech-Consultant-Student/1.0"
}

# Start with 10 articles for testing.
# We can increase this after checking the results.
MAX_ARTICLES = 10

OUTPUT_FILE = Path(__file__).parent / "articles.json"


def get_article_urls():
    """Read the sitemap and collect article URLs."""

    print("Reading sitemap...")

    response = requests.get(
        SITEMAP_URL,
        headers=HEADERS,
        timeout=30
    )
    response.raise_for_status()

    root = ET.fromstring(response.content)

    namespace = {
        "s": "http://www.sitemaps.org/schemas/sitemap/0.9"
    }

    articles = []

    for item in root.findall(".//s:url", namespace):
        location = item.find("s:loc", namespace)
        last_modified = item.find("s:lastmod", namespace)

        if location is None or not location.text:
            continue

        url = location.text.strip()

        if "/support/solutions/articles/" not in url:
            continue

        articles.append({
            "url": url,
            "last_modified": (
                last_modified.text
                if last_modified is not None
                else None
            )
        })

    print(f"Found {len(articles)} article URLs.")

    return articles


def scrape_article(session, article_info):
    """Extract useful information from one article."""

    url = article_info["url"]

    try:
        response = session.get(
            url,
            timeout=30
        )
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        article_body = soup.select_one(".article-body")

        if article_body is None:
            print(f"Article content not found: {url}")
            return None

        heading = soup.find("h1")

        title = (
            heading.get_text(" ", strip=True)
            if heading
            else (soup.title.get_text(" ", strip=True) if soup.title else url)
        )

        content = article_body.get_text(
            " ",
            strip=True
        )

        images = []

        for image in article_body.find_all("img"):
            image_url = image.get("src") or image.get("data-src")

            if image_url:
                images.append({
                    "url": urljoin(url, image_url),
                    "alt": image.get("alt", "")
                })

        return {
            "title": title,
            "url": url,
            "last_modified": article_info["last_modified"],
            "content": content,
            "images": images
        }

    except requests.RequestException as error:
        print(f"Request failed for {url}: {error}")
        return None


def main():
    """Run the article collection process."""

    article_urls = get_article_urls()

    # Use a small batch first.
    article_urls = article_urls[:MAX_ARTICLES]

    collected_articles = []

    with requests.Session() as session:
        session.headers.update(HEADERS)

        for number, article_info in enumerate(article_urls, start=1):

            print(
                f"\nScraping article {number}/{len(article_urls)}"
            )

            article = scrape_article(session, article_info)

            if article:
                collected_articles.append(article)
                print(f"Collected: {article['title']}")

            # Be polite to the website.
            time.sleep(1.5)

            # Save progress after every article.
            OUTPUT_FILE.write_text(
                json.dumps(
                    collected_articles,
                    indent=4,
                    ensure_ascii=False
                ),
                encoding="utf-8"
            )

    print("\nScraping completed!")
    print(f"Successfully collected: {len(collected_articles)}")
    print(f"Saved articles to: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
