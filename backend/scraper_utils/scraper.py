import requests
from requests import RequestException
url="https://myghmarket.com/product-tag/local-clothing/?v=19b19ffc30ca"

def fetch_page(url=url, timeout=5):
    try:
        response = requests.get(url, timeout=timeout)
        response.raise_for_status()
        return response.text
    except RequestException as e:
        raise RuntimeError(f"Request failed: {e}")