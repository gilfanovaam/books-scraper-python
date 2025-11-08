import requests
from bs4 import BeautifulSoup
from typing import List, Dict


def get_book_data(book_url: str) -> Dict[str, object]:
    """
    Получает данные о книге с одной страницы сайта Books to Scrape.

    Args:
        book_url (str): URL страницы книги.

    Returns:
        Dict[str, object]: Словарь с информацией о книге.
    """
    response = requests.get(book_url)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")

    title = soup.h1.text.strip() if soup.h1 else ""
    price = soup.select_one(".price_color")
    price = price.text.strip() if price else ""
    availability = soup.select_one(".availability")
    availability = availability.text.strip() if availability else ""

    rating_tag = soup.select_one(".star-rating")
    rating_map = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}
    rating = 0
    if rating_tag:
        for cls in rating_tag["class"]:
            if cls in rating_map:
                rating = rating_map[cls]

    description = ""
    description_tag = soup.select_one("#product_description")
    if description_tag:
        if description_tag.find_next_sibling("p"):
            description = description_tag.find_next_sibling("p").text.strip()

    product_info = {}
    table = soup.select_one("table.table.table-striped")
    if table:
        for row in table.find_all("tr"):
            key = row.th.text.strip()
            value = row.td.text.strip()
            product_info[key] = value

    return {
        "title": title,
        "price": price,
        "rating": rating,
        "availability": availability,
        "description": description,
        "product_info": product_info,
    }


def scrape_books(is_save: bool = False) -> List[Dict[str, object]]:
    """
    Собирает данные обо всех книгах с сайта Books to Scrape.

    Args:
        is_save (bool): Флаг для сохранения результата в файл books_data.txt.

    Returns:
        List[Dict[str, object]]: Список словарей с данными по каждой книге.
    """
    base_url = "http://books.toscrape.com/catalogue/page-{}.html"
    all_books = []
    page_num = 1

    while True:
        url = base_url.format(page_num)
        response = requests.get(url)
        if response.status_code == 404:
            break

        soup = BeautifulSoup(response.text, "html.parser")
        books_links = [a['href'] for a in soup.select("article.product_pod h3 a")]
        if not books_links:
            break

        for link in books_links:
            book_url = "http://books.toscrape.com/catalogue/" + link
            book_data = get_book_data(book_url)
            all_books.append(book_data)

        page_num += 1

    if is_save:
        with open("books_data.txt", "w", encoding="utf-8") as f:
            for book in all_books:
                f.write(str(book) + "\n")

    return all_books
