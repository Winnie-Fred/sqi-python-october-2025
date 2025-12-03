import requests

def fetch_user_data():
    url = "https://jsonplaceholder.typicode.com/users"

    response = requests.get(url).json()
    return [data['username'] for data in response]


