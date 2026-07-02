import requests 

def test_get_user(url , session):
    response = session.get(f"{url}/users/1" , timeout=6)
    data =response.json()
    assert response.status_code ==200 , "status code not as expected"
    assert "name" in data

def test_get_all_users(url , session):
    response = session.get(f"{url}/users" , timeout=6)
    data = response.json()
    assert response.status_code ==200 , "status code not as expected"
    assert len(data)==10 , "USERS not equal to 100"
    