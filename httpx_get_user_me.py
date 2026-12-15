import httpx


payload = {
    "email": "user22@example.com",
    "password": "user22"
}

login_response = httpx.post("http://localhost:8000/api/v1/authentication/login", json=payload)
login_response_data = login_response.json()

headers = {"Authorization": f"Bearer {login_response_data.get("token").get('accessToken')}"}
user_view = httpx.get(f"http://localhost:8000/api/v1/users/me", headers=headers)
print("Status code: ", user_view.status_code)
print("Response: ", user_view.json())