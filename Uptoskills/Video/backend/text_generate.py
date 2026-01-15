import requests

data = {
    "course": "React.js",
    "topic": "Introduction to REACT.js",
    "celebrity": "salman"
}

response = requests.post("http://127.0.0.1:8000/generate", json=data)
print(response.json())
