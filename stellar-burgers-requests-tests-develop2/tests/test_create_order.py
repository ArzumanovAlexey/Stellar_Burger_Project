import allure


class TestCreateOrder:
    @allure.feature('Создание заказа')
    @allure.story('Успешное создание заказа авторизованным пользователем')
    @allure.severity(allure.severity_level.CRITICAL)
    def test_create_order_authorized_user_success(self, create_user_api, login_user_api, create_order_api, random_user_payload_for_create,
                                                  random_ingredient_ids, delete_user):
        with allure.step("Создание пользователя"):
            create_user_api.create_user(random_user_payload_for_create)

        with allure.step("Логин пользователя и получение токена"):
            response_login = login_user_api.login_user(random_user_payload_for_create)
            token = response_login.json()['accessToken'].replace('Bearer ', '')

        with allure.step("Создание заказа с ингредиентами"):
            response = create_order_api.create_order(random_ingredient_ids, token)

        with allure.step("Проверка успешного создания заказа"):
            assert response.status_code == 200
            assert response.json()['success'] == True

        with allure.step("Удаление пользователя"):
            delete_user(token)

    @allure.feature('Создание заказа')
    @allure.story('Ошибка при создании заказа неавторизованным пользователем')
    @allure.severity(allure.severity_level.CRITICAL)
    def test_create_order_unauthorized_user_error(self, create_user_api, create_order_api, random_ingredient_ids):
        with allure.step("Попытка создания заказа без авторизации"):
            response = create_order_api.create_order(random_ingredient_ids)

        with allure.step("Проверка ошибки авторизации"):
            assert response.status_code == 401

    @allure.feature('Создание заказа')
    @allure.story('Ошибка при создании заказа без ингредиентов')
    @allure.severity(allure.severity_level.NORMAL)
    def test_create_order_no_ingredients_error(self, create_user_api, login_user_api, create_order_api, random_user_payload_for_create,
                                               delete_user):
        with allure.step("Создание пользователя"):
            create_user_api.create_user(random_user_payload_for_create)

        with allure.step("Логин пользователя и получение токена"):
            response_login = login_user_api.login_user(random_user_payload_for_create)
            token = response_login.json()['accessToken'].replace('Bearer ', '')

        with allure.step("Попытка создания заказа без ингредиентов"):
            response = create_order_api.create_order(token=token)

        with allure.step("Проверка ошибки отсутствия ингредиентов"):
            assert response.status_code == 400
            assert response.json() == {'success': False, 'message': 'Ingredient ids must be provided'}

        with allure.step("Удаление пользователя"):
            delete_user(token)

    @allure.feature('Создание заказа')
    @allure.story('Ошибка при создании заказа с некорректным хэшем ингредиентов')
    @allure.severity(allure.severity_level.NORMAL)
    def test_create_order_incorrect_hash_error(self, create_user_api, login_user_api, create_order_api, random_user_payload_for_create, delete_user):
        with allure.step("Создание пользователя"):
            create_user_api.create_user(random_user_payload_for_create)

        with allure.step("Логин пользователя и получение токена"):
            response_login = login_user_api.login_user(random_user_payload_for_create)
            token = response_login.json()['accessToken'].replace('Bearer ', '')

        with allure.step("Попытка создания заказа с некорректным ингредиентом"):
            response = create_order_api.create_order({
                "ingredients": ["no_existing_ingredient"]
            }, token)

        with allure.step("Проверка ошибки сервера"):
            assert response.status_code == 500

        with allure.step("Удаление пользователя"):
            delete_user(token)
