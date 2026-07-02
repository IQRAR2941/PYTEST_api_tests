import  requests


def test_get_post(url , session):
    response = session.get(f"{url}/posts/1" , timeout=6)
    data = response.json()
    assert response.status_code ==200 , " status code is not 200"
    assert "title" in data , " title not visible in response."

def test_create_post(url , session):
    body = {
        "title" : "abc"
    }
    response =  session.post(f"{url}/posts" , timeout=6 , json=body)
    data = response.json()
    assert response.status_code==201 , " Unable to create post !"
    assert "id" in data
