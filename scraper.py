import requests
from bs4 import BeautifulSoup
import pandas as pd
import time 

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (HTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

BASE_URL = "https://books.toscrape.com/catalogue/page.html"

def parse_books(pages_to_scrape=3) :
    results = []

    for page in range(1, pages_to_scrape + 1) : 
        url = f"https://books.toscrape.com/catalogue/page-{page}.html"
        print(f"Парсим страницу {page}: {url}")

        response = requests.get(url, headers=HEADERS)
        if response.status_code != 200 :
            print (f"Ошибка доступа к странице {page}: статус {response.status_code}")
            break

        response.encoding = "utf-8"
        soup = BeautifulSoup(response.text, "html.parser")

        books = soup.find_all("article", class_="product_pod")

    for book in books:
            title = book.h3.a["title"]
            price = book.find("p", class_="price_color").text.strip()
            availability = book.find("p", class_="instock availability").text.strip()
            link = "https://books.toscrape.com/catalogue/" + book.h3.a["href"]

            results.append({
                "Title": title,
                "Price": price,
                "Availability": availability,
                "URL": link
            })

    time.sleep(0.5)
    return results

if __name__ == "__main__":
    data = parse_books(pages_to_scrape=3)

    df = pd.DataFrame(data)
    df.to_excel("scraped_products.xlsx", index=False)
    df.to_csv("scraped_products.csv", index=False)
    
    print(f"\nГотово! Собрано товаров: {len(df)}. Файлы сохранены.")