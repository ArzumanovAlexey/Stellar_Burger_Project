import allure


class TestChangeUserData:
    @allure.feature('Изменение данных пользователя')
    @allure.story('Успешное изменение всех полей авторизованным пользователем')
    @allure.severity(allure.severity_level.CRITICAL)
    def test_change_user_data_authorized_all_fields_success(self, create_user_api, login_user_api, random_user_payload_for_create, delete_user,
                                                            change_user_data_api):
        with allure.step("Создание пользователя"):
            create_user_api.create_user(random_user_payload_for_create)

        with allure.step("Логин пользователя и получение токена"):
            response = login_user_api.login_user(random_user_payload_for_create)
            token = response.json()['accessToken'].replace('Bearer ', '')

        with allure.step("Подготовка данных для изменения"):
            payload = {
                'email': '123' + random_user_payload_for_create['email'],
                'password': 'qwe' + random_user_payload_for_create['password'],
                'name': 'ty' + random_user_payload_for_create['name']
            }

        with allure.step("Изменение данных пользователя"):
            response = change_user_data_api.change_user_data(payload, token)

        with allure.step("Проверка статус кода и данных ответа"):
            assert response.status_code == 200
            assert response.json()['user']['email'] == payload['email']
            assert response.json()['user']['name'] == payload['name']

        with allure.step("Проверка возможности логина с новыми данными"):
            response = login_user_api.login_user(payload)
            assert response.status_code == 200

        with allure.step("Удаление пользователя"):
            delete_user(response.json()['accessToken'])

    @allure.feature('Изменение данных пользователя')
    @allure.story('Ошибка при изменении данных неавторизованным пользователем')
    @allure.severity(allure.severity_level.CRITICAL)
    def test_change_user_data_unauthorized_all_fields_error(self, random_user_payload_for_create, change_user_data_api):
        with allure.step("Подготовка данных для изменения"):
            payload = {
                'email': '61y' + random_user_payload_for_create['email'],
                'password': 'tes' + random_user_payload_for_create['password'],
                'name': 'tik' + random_user_payload_for_create['name']
            }

        with allure.step("Попытка изменения данных без авторизации"):
            response = change_user_data_api.change_user_data(payload)

        with allure.step("Проверка ошибки авторизации"):
            assert response.status_code == 401
            assert response.json() == {'success': False, 'message': 'You should be authorised'}
