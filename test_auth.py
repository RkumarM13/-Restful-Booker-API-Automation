import requests

def test_create_auth_token_valid(api_url):
    payload = {
       "username" :"admin",
       "password" :"password123"
    }
    response = requests.post(f"{api_url}/auth",json = payload)
    assert response.status_code == 200
    data = response.json()
    assert "token" in data 
    assert len(data["token"]) >0

#for invalid test login 
def test_create_auth_token_invalid(api_url):
    payload = {
        "username":"admin",
        "password":"wrongpassword"
    }
    response = requests.post(f"{api_url}/auth",json =  payload)
    assert response.status_code == 200
    data = response.json()
    assert data["reason"] == "Bad credentials"
