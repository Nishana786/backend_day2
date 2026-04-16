import requests

# GET
print("---- GET ----")
res = requests.get("https://jsonplaceholder.typicode.com/posts/1")
print(res.json())

# POST
print("---- POST ----")
data = {
    "title": "test",
    "body": "hello",
    "userId": 1
}
res = requests.post("https://jsonplaceholder.typicode.com/posts", json=data)
print(res.json())

# PUT
print("---- PUT ----")
data = {
    "id": 1,
    "title": "updated",
    "body": "new data",
    "userId": 1
}
res = requests.put("https://jsonplaceholder.typicode.com/posts/1", json=data)
print(res.json())

# PATCH
print("---- PATCH ----")
data = {"title": "patched"}
res = requests.patch("https://jsonplaceholder.typicode.com/posts/1", json=data)
print(res.json())

# DELETE
print("---- DELETE ----")
res = requests.delete("https://jsonplaceholder.typicode.com/posts/1")
print(res.status_code)