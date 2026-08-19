import random

import requests

from config import (
    BASE_URL,
    INGREDIENTS_ENDPOINT,
    LOGIN_ENDPOINT,
    ORDER_ENDPOINT,
    REGISTER_ENDPOINT,
    USER_ENDPOINT,
)


class APIClient:
    def __init__(self):
        self.session = requests.Session()

    def register_user(self, email, password, name):
        try:
            return self.session.post(
                BASE_URL + REGISTER_ENDPOINT,
                json={"email": email, "password": password, "name": name},
                timeout=5,
            )
        except requests.exceptions.RequestException:
            return None

    def login_user(self, email, password):
        try:
            return self.session.post(
                BASE_URL + LOGIN_ENDPOINT,
                json={"email": email, "password": password},
                timeout=5,
            )
        except requests.exceptions.RequestException:
            return None

    def delete_user(self, access_token):
        if access_token:
            try:
                return self.session.delete(
                    BASE_URL + USER_ENDPOINT,
                    headers={"Authorization": access_token},
                    timeout=5,
                )
            except requests.exceptions.RequestException:
                return None
        return None

    def create_test_user(self):
        email = f"test_{random.randint(100000, 99999999)}@example.com"
        password = "Password123!"
        name = "Test User"
        response = self.register_user(email, password, name)

        if response is None:
            raise Exception("API недоступен")

        if response.status_code != 200:
            raise Exception(f"Failed to create user: {response.status_code}")

        data = response.json()
        access_token = data.get("accessToken")
        if not access_token:
            raise Exception("No accessToken in response")

        return {
            "email": email,
            "password": password,
            "name": name,
            "access_token": access_token,
        }

    def get_ingredients(self):
        try:
            response = self.session.get(BASE_URL + INGREDIENTS_ENDPOINT, timeout=5)
            response.raise_for_status()
            return response.json()["data"]
        except requests.exceptions.RequestException:
            return []

    def create_order(self, access_token):
        if not access_token:
            raise Exception("Не передан токен для создания заказа")
            
        ingredients = self.get_ingredients()
        if not ingredients:
            raise Exception("Не удалось получить ингредиенты")
            
        bun = next(item for item in ingredients if item["type"] == "bun")
        filling = next(item for item in ingredients if item["type"] != "bun")
        
        try:
            response = self.session.post(
                BASE_URL + ORDER_ENDPOINT,
                headers={"Authorization": access_token},
                json={"ingredients": [bun["_id"], filling["_id"], bun["_id"]]},
                timeout=5,
            )
            response.raise_for_status()
            return str(response.json()["order"]["number"])
        except requests.exceptions.RequestException as e:
            raise Exception(f"Не удалось создать заказ: {e}")