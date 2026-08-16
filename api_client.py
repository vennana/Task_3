import requests
import json
from config import BASE_URL, REGISTER_ENDPOINT, LOGIN_ENDPOINT, USER_ENDPOINT

class APIClient:
    def __init__(self):
        self.base_url = BASE_URL
        self.session = requests.Session()

    def register_user(self, email, password, name):
        data = {
            "email": email,
            "password": password,
            "name": name
        }
        response = self.session.post(self.base_url + REGISTER_ENDPOINT, data=json.dumps(data))
        return response

    def login_user(self, email, password):
        data = {
            "email": email,
            "password": password
        }
        response = self.session.post(self.base_url + LOGIN_ENDPOINT, data=json.dumps(data))
        return response

    def delete_user(self, access_token):
        if access_token:
            self.session.headers.update({"Authorization": access_token})
            response = self.session.delete(self.base_url + USER_ENDPOINT)
            return response
        return None

    def create_test_user(self):
        import random
        email = f"test_user_{random.randint(100000, 999999)}@example.com"
        password = "Password123!"
        name = "Test User"
        response = self.register_user(email, password, name)
        if response.status_code == 200:
            access_token = response.json().get("accessToken")
            return email, password, name, access_token
        else:
            return None, None, None, None
