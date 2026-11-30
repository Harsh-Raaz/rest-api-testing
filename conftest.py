
import pytest
import requests

from logger import logger
from config import BASE_URL, REQUEST_TIMEOUT


@pytest.fixture
def base_url():
    return BASE_URL



@pytest.fixture
def api():

    session = requests.Session()

    def log_response(response, *args, **kwargs):
        logger.info(
            "%s %s | Status: %s",
            response.request.method,
            response.url,
            response.status_code
        )

    session.hooks["response"].append(log_response)

    # Set default timeout for every request
    original_request = session.request

    def request_with_timeout(method, url, **kwargs):
        kwargs.setdefault("timeout", REQUEST_TIMEOUT)
        return original_request(method, url, **kwargs)

    session.request = request_with_timeout

    logger.info("API test session started")

    yield session

    session.close()

    logger.info("API test session closed")

