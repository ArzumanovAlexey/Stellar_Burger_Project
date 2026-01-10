import requests

from urls import BASE_URL


class GetOrderUser:
    def __init__(self):
        self.base_url = BASE_URL

    def get_order_user(self, token=None):
        headers = {
            'Authorization': f'Bearer {token}'
        }
        return requests.get(f"{self.base_url}/api/orders", headers=headers)
