import requests

from urls import BASE_URL


class ChangeUserData:
    def __init__(self):
        self.base_url = BASE_URL

    def change_user_data(self, payload, token=None):
        headers = {
            'Authorization': f'Bearer {token}'
        }
        return requests.patch(f"{self.base_url}/api/auth/user",json=payload, headers=headers)