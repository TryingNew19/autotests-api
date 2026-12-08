import httpx

response = httpx.get(
    "https://jsonplaceholder.typicode.com/todos/1")

print(response.status_code)
print(response.json())

data = {
    "title": "Новая задача",
    "completed": False,
    "userId": 1
}

response = httpx.post("https://jsonplaceholder.typicode.com/todos", json=data)

print(response.status_code)
print(response.json())

data = {"username": "testuser", "password": "12345"}

response = httpx.post("https://httpbin.org/post", data=data)

print(response.status_code)
print(response.request.headers)
print(response.json())

headers = {"Authorization": "Bearer my_secret_token"}
response = httpx.post("https://httpbin.org/post", headers=headers)

print(response.request.headers)
print(response.json())

params = {"userId": 1}
response = httpx.get("https://jsonplaceholder.typicode.com/todos", params=params)
print(response.url)
print(response.json())

# files = {"file": {"example.txt", open("example.txt", "rb")}}
# response = httpx.post("https://httpbin.org/anything", files=files)
#
# print(response.json())
with httpx.Client() as client:
    response1 = client.get("https://jsonplaceholder.typicode.com/todos/1")
    response2 = client.get("https://jsonplaceholder.typicode.com/todos/2")
print(response1.json())
print(response2 .json())

client = httpx.Client(headers={"Authorization": "Bearer my_secret_token"})
response = client.get("https://httpbin.org/anything/get")

print(response.json())

try:
    response = httpx.get(
        "https://jsonplaceholder.typicode.com/todos/invalid-url")
    response.raise_for_status()
except httpx.HTTPError as e:
    print(f"Ошибка запроса: {e}")