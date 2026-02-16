import requests
import time
from bs4 import BeautifulSoup

KEYWORDS = ['дизайн', 'фото', 'web', 'python']

BASE_URL = 'https://habr.com'
URL = 'https://habr.com/ru/articles/all/'

HEADERS = {
    'User-Agent': 'Mozilla/5.0'
}


def get_articles():
    print("Подождите, идет обработка статей...\n")

    try:
        response = requests.get(URL, headers=HEADERS, timeout=10)
        response.raise_for_status()
    except Exception as e:
        print("Ошибка при получении списка статей:", e)
        return

    soup = BeautifulSoup(response.text, 'html.parser')
    articles = soup.find_all('article')

    print(f"Найдено статей: {len(articles)}\n")

    for index, article in enumerate(articles, start=1):
        print(f"Проверка статьи {index}...")

        time_tag = article.find('time')
        date = time_tag.get('title') if time_tag else "Дата не найдена"

        title_tag = article.find('h2')
        if not title_tag:
            continue

        link_tag = title_tag.find('a')
        if not link_tag:
            continue

        title = link_tag.text.strip()
        href = link_tag.get('href')
        if not href:
            continue

        link = BASE_URL + href

        preview_block = article.find(class_='article-formatted-body')
        preview_text = preview_block.text.lower() if preview_block else ""

        found = False

        for word in KEYWORDS:
            if word.lower() in title.lower() or word.lower() in preview_text:
                found = True
                break

        
        if not found:
            try:
                time.sleep(1)
                article_response = requests.get(link, headers=HEADERS, timeout=10)
                article_response.raise_for_status()

                article_soup = BeautifulSoup(article_response.text, 'html.parser')

                full_content = article_soup.find('div', class_='article-formatted-body')
                if full_content:
                    full_text = full_content.text.lower()
                    for word in KEYWORDS:
                        if word.lower() in full_text:
                            found = True
                            break

            except Exception as e:
                print("Ошибка при загрузке статьи:", e)
                continue

        if found:
            print(f"\n{date} — {title}")
            print(link)
            print("-" * 80)

    print("\nГотово")


if __name__ == '__main__':
    get_articles()
