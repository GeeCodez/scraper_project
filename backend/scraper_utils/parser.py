from bs4 import BeautifulSoup

def parse_products(html):

    soup = BeautifulSoup(html, "html.parser")

    for product in soup.select("div.product-small"):

        link_tag = product.select_one(".product-title a")
        price_tag = product.select_one(".price")

        if not link_tag or not price_tag:
            continue

        name = link_tag.get_text(strip=True)
        url = link_tag["href"]
        price = price_tag.get_text(strip=True)

        product_type = None
        for c in product.get("class", []):
            if "product-type" in c:
                product_type = c

        if name and url:
            yield{
                "name": name,
                "url": url,
                "price_range": price,
                "type": product_type
            }
