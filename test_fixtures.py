import requests
import pytest


@pytest.fixture
def base_url():
    return "https://jsonplaceholder.typicode.com"

@pytest.fixture(scope="module")
def api_session():
    with requests.Session() as  session:
        session.headers.update({
            "Content-Type" : "application/json"
        })

        yield session


def test_get_all_posts(base_url , api_session):
    response= api_session.get(f"{base_url}/posts" , timeout=6)
    data  =response.json()
    assert response.status_code == 200 , f"Error in status code ...expected 200 but got {response.status_code}"
    assert isinstance(data , list)
    assert len(data) == 100 , "NOT 100 posts recieved ! "

def test_create_post(base_url , api_session):
    body ={
        "title" : "abc"
    }
    response = api_session.post(f"{base_url}/posts" , json=body , timeout = 6)
    data = response.json()
    assert response.status_code == 201  , "Unable to create post"
    assert data["title"]=="abc" , "title doesnt match ! "

def test_get_single_post(base_url , api_session):
    response = api_session.get(f"{base_url}/posts/1" , timeout=6)
    data = response.json()
    assert data["id"]==1 , "id doesnot match expected !"
    assert response.status_code==200 , "status code not 200 !"