import requests

from urls import BASE_URL


class GetIngredients:
    def __init__(self):
        self.base_url = BASE_URL

    def get_ingredients(self):
        return requests.get(f"{self.base_url}/api/ingredients")
