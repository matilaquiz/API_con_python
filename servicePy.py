import requests


print("Service Python file")
api_post="https://jsonplaceholder.typicode.com/posts/"
response=requests.get(api_post)
print(response.json()[0]["title"])