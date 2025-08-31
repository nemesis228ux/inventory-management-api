import json

def test_create_category(client, test_create_user):
  # simuler un login pr avoir access_token
  login_response = client.post(
    '/login', 
    data = {
      "username":'testUser',
      "password": '1234'
    }
  )

  data = login_response.get_json()
  access_token = data["access_token"]

  ## post pour creer une category
  response = client.post(
    "/categories", 
    json={"name":"Electronics"},
    headers={"Authorization":f"Bearer {access_token}"}
  )
  
  assert response.status_code == 201
  data = response.get_json()
  assert data["name"] == "Electronics"


# def test_get_category(client):
#   ## essayer d'obtenir une category
  