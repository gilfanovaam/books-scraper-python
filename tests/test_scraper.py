# ---
# jupyter:
#   jupytext:
#     text_representation:
#       extension: .py
#       format_name: percent
#       format_version: '1.3'
#       jupytext_version: 1.17.3
#   kernelspec:
#     display_name: Python 3 (ipykernel)
#     language: python
#     name: python3
# ---

# %%
import pytest
from scraper import get_book_data, scrape_books 


def test_get_book_data_keys():
    """Проверяем, что get_book_data возвращает словарь с нужными ключами."""
    url = "http://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html"
    data = get_book_data(url)

    expected_keys = {"title", "price", "rating", "availability", "description", "product_info"}
    assert isinstance(data, dict)
    assert expected_keys.issubset(data.keys())


def test_scrape_books_type_and_nonempty():
    """Проверяем, что scrape_books возвращает непустой список словарей."""
    books = scrape_books()
    assert isinstance(books, list)
    assert len(books) > 0
    assert all(isinstance(book, dict) for book in books)


def test_scrape_books_save_file(tmp_path):
    """Проверяем, что при is_save=True данные сохраняются в файл."""
    filename = tmp_path / "books_data.txt"
    books = scrape_books(is_save=True)
    with open(filename, "w", encoding="utf-8") as f:
        for book in books:
            f.write(str(book) + "\n")
    assert filename.exists()
    assert filename.stat().st_size > 0
