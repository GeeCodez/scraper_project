from scraper_utils.parser import parse_products

html ="""
        <div class="product-small product-type-electronics">
            <div class="product-title"><a href="/product1">Product One</a></div>
            <div class="price">$10 - $20</div>
        </div>
        <div class="product-small product-type-clothing">
            <div class="product-title"><a href="/product2">Product Two</a></div>
            <div class="price">$15 - $30</div>
        </div>
        <div class="product-small">
            <div class="price">$5</div> <!-- missing name -->
        </div>
    """

def test_parse_products_extracts_data():

    products = list(parse_products(html))
    assert len(products) == 2  # skips product with missing name
    assert products[0]["name"] == "Product One"
    assert products[0]["url"] == "/product1"
    assert products[0]["price_range"] == "$10 - $20"
    assert products[0]["type"] == "product-type-electronics"
    assert products[1]["name"] == "Product Two"
    assert products[1]["type"] == "product-type-clothing"