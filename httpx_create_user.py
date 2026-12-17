import httpx
from tools.fakers import get_random_email

payload ={
  "email": get_random_email(),
  "password": "user3",
  "lastName": "user1",
  "firstName": "user1",
  "middleName": "user1"
}

response = httpx.post("http://localhost:8000/api/v1/users", json=payload)
print(response.status_code)
print(response.json())