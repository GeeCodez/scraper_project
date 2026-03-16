import os
import csv
import pytest
from scraper_utils.exporter import export_products_to_csv

@pytest.fixture
def sample_products():
    return [
        {
            "name": "Product A",
            "url": "https://example.com/product-a",
            "price_range": "₵50 - ₵100",
            "type": "product-type-variable"
        },
        {
            "name": "Product B",
            "url": "https://example.com/product-b",
            "price_range": "₵200",
            "type": "product-type-simple"
        }
    ]

def test_save_products_to_csv(tmp_path, sample_products):
    csv_file = tmp_path / "products.csv"
    export_products_to_csv(sample_products, csv_file)
    assert csv_file.exists()

    with open(csv_file, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
        
    assert len(rows) == len(sample_products)

    for original, written in zip(sample_products, rows):
        assert original["name"] == written["name"]
        assert original["url"] == written["url"]
        assert original["price_range"] == written["price_range"]
        assert original["type"] == written["type"]