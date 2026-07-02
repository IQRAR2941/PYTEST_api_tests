import pytest 
import requests


@pytest.fixture(scope="module")
def url():
    return "https://jsonplaceholder.typicode.com"

@pytest.fixture(scope="module")
def session():
    with requests.Session() as session:
        session.headers.update({
            "Content-Type" : "application/json"
        })
        yield session

