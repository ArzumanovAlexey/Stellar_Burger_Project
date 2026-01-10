import requests

from urls import BASE_URL


class CreateOrder:
    def __init__(self):
        self.base_url = BASE_URL

    def create_order(self, payload=None, token=None):
        headers = {
            'Authorization': f'Bearer {token}'
        }
        return requests.post(f"{self.base_url}/api/orders", json=payload, headers=headers)
