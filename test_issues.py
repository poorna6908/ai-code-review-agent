import requests

API_KEY = "sk-test-12345-fake"   # hardcoded secret (fake)

def get_user(username):
    query = "SELECT * FROM users WHERE name = '" + username + "'"   # SQL built by joining strings
    return query

def fetch_data(url):
    response = requests.get(url)      # no timeout, no error handling
    return response.json()

def process(items):
    unused = 42                       # unused variable
    result = []
    for i in range(len(items)):
        result.append(items[i] * 2)
    return result
