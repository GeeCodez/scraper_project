from unittest.mock import patch, Mock
import pytest
from scraper_utils.scraper import fetch_page
import requests


def test_fetch_page_returns_html():
    with patch("scraper_utils.scraper.requests") as mock_requests:
        mock_requests.get.return_value.text = "<html><body><h1></h1></body></html>"
        mock_requests.get.return_value.raise_for_status = Mock()
        mock_requests.get.return_value.status_code = 200

        response = fetch_page("https://example.com")

        assert "html" in response.lower()
        mock_requests.get.assert_called_once_with("https://example.com", timeout=5)


def test_fetch_page_raises_exception_on_bad_status():
    with patch("scraper_utils.scraper.requests") as mock_requests:
        http_error=requests.HTTPError("404 Client Error")
        mock_requests.get.return_value.text = "Not Found"
        mock_requests.get.return_value.raise_for_status.side_effect=http_error
        mock_requests.get.return_value.status_code = 404

        with pytest.raises(RuntimeError):
            fetch_page("https://example.com")

        mock_requests.get.assert_called_once_with("https://example.com", timeout=5)


def test_fetch_page_raises_exception_on_request_failure():
    with patch("scraper_utils.scraper.requests") as mock_requests:
        mock_requests.get.side_effect = requests.RequestException("Network error")

        with pytest.raises(RuntimeError):
            fetch_page("https://example.com")

        mock_requests.get.assert_called_once_with("https://example.com", timeout=5)