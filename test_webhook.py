import requests

url = "webhook-testing-url"

url_message = "Hi, how are you?"
request_message = {"message": url_message}

response = requests.post(url, json = request_message)

print(response.status_code)

print(response.json())
