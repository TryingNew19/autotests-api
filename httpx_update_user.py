import httpx
from tools.fakers import get_random_email


# Создать пользователя
email = get_random_email()
password = "user3"
payload ={
  "email": email,
  "password": password,
  "lastName": "user1",
  "firstName": "user1",
  "middleName": "user1"
}

response = httpx.post("http://localhost:8000/api/v1/users", json=payload)
print(response.status_code)
print(response.json())

# авторизоваться с данными только что созданного пользователя
payload_auth = {
    "email": email,
    "password": password
}

login_response = httpx.post("http://localhost:8000/api/v1/authentication/login", json=payload_auth)
login_response_data = login_response.json()
print(login_response_data)

# обновление пользователя
payload.pop("password")
payload["email"] = get_random_email()
headers = {
    "Authorization": f"Bearer {login_response_data['token']['accessToken']}"
}
update_response = (
    httpx.patch(f"http://localhost:8000/api/v1/users/{response.json().get('user').get('id')}",
                json=payload, headers=headers))
print(update_response.status_code)
print(update_response.json())
