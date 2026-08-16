# api_client.py

import requests
import json
import random
from config import BASE_URL


class APIClient:
    def __init__(self):
        self.base_url = BASE_URL
        self.session = requests.Session()

    def register_user(self, email, password, name):
        """Регистрация нового пользователя"""
        data = {
            "email": email,
            "password": password,
            "name": name
        }
        # Правильный эндпоинт для регистрации
        response = self.session.post(
            self.base_url + "api/auth/register",
            json=data
        )
        print(f"Register response status: {response.status_code}")
        print(f"Register response body: {response.text}")
        return response

    def login_user(self, email, password):
        """Авторизация пользователя"""
        data = {
            "email": email,
            "password": password
        }
        # Правильный эндпоинт для логина
        response = self.session.post(
            self.base_url + "api/auth/login",
            json=data
        )
        return response

    def delete_user(self, access_token):
        """Удаление пользователя"""
        if access_token:
            self.session.headers.update({"Authorization": access_token})
            response = self.session.delete(self.base_url + "api/auth/user")
            return response
        return None

    def create_test_user(self):
        """Создание тестового пользователя"""
        email = f"test_user_{random.randint(100000, 999999)}@example.com"
        password = "Password123!"
        name = "Test User"
        response = self.register_user(email, password, name)
        if response.status_code == 200:
            data = response.json()
            access_token = data.get("accessToken")
            return email, password, name, access_token
        return None, None, None, None