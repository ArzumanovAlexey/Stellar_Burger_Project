import pytest
from faker import Faker
import random

from api.change_user_data import ChangeUserData
from api.create_order import CreateOrder
from api.create_user import CreateUser
from api.get_ingredients import GetIngredients
from api.get_order_user import GetOrderUser
from api.login_user import LoginUser
from api.delete_user import DeleteUser


@pytest.fixture
def delete_user_api():
    return DeleteUser()


@pytest.fixture
def create_user_api():
    return CreateUser()


@pytest.fixture
def login_user_api():
    return LoginUser()


@pytest.fixture
def change_user_data_api():
    return ChangeUserData()


@pytest.fixture
def get_ingredients_api():
    return GetIngredients()


@pytest.fixture
def create_order_api():
    return CreateOrder()


@pytest.fixture
def get_order_user():
    return GetOrderUser()


@pytest.fixture
def random_user_payload_for_create():
    fake = Faker('ru_RU')
    return {
        'email': fake.email(),
        'password': fake.password(),
        'name': fake.user_name()
    }


@pytest.fixture
def login_delete_user(login_user_api, delete_user_api):
    def delete_user(payload):
        response = login_user_api.login_user(payload)
        if response.status_code == 200:
            token = response.json()['accessToken'].replace('Bearer ', '')
            delete_user_api.delete_user(token)

    return delete_user


@pytest.fixture
def delete_user(login_user_api, delete_user_api):
    def delete_user(access_token):
        token = access_token.replace('Bearer ', '')
        delete_user_api.delete_user(token)

    return delete_user


@pytest.fixture
def random_ingredient_ids(get_ingredients_api):
    response = get_ingredients_api.get_ingredients()
    data = response.json()
    random_ingredients = random.sample(data["data"], 2)
    return [ingredient["_id"] for ingredient in random_ingredients]


@pytest.fixture
def user_token(create_user_api, login_user_api, random_user_payload_for_create):
    create_user_api.create_user(random_user_payload_for_create)
    response = login_user_api.login_user(random_user_payload_for_create)
    return response.json()['accessToken'].replace('Bearer ', '')
