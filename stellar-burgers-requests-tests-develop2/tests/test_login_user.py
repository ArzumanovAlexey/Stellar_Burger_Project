import allure


class TestLoginUser:
    @allure.feature('Логин пользователя')
    @allure.story('Успешный логин пользователя')
    @allure.severity(allure.severity_level.CRITICAL)
    def test_login_user_success(self, login_user_api, create_user_api, delete_user, random_user_payload_for_create):
        with allure.step("Создание пользователя"):
            create_user_api.create_user(random_user_payload_for_create)

        with allure.step("Логин пользователя"):
            response = login_user_api.login_user(random_user_payload_for_create)

        with allure.step("Проверка успешного логина"):
            assert response.status_code == 200
            assert response.json()['user']['email'] == random_user_payload_for_create['email']
            assert response.json()['user']['name'] == random_user_payload_for_create['name']

        with allure.step("Удаление пользователя"):
            delete_user(response.json()['accessToken'])

    @allure.feature('Логин пользователя')
    @allure.story('Ошибка при логине с некорректным паролем')
    @allure.severity(allure.severity_level.NORMAL)
    def test_login_user_incorrect_password_error(self, login_user_api, create_user_api, random_user_payload_for_create, login_delete_user):
        with allure.step("Создание пользователя"):
            create_user_api.create_user(random_user_payload_for_create)

        with allure.step("Попытка логина с некорректным паролем"):
            response = login_user_api.login_user(payload={
                'email': random_user_payload_for_create['email'],
                'password': 'ohoho123666'
            })

        with allure.step("Проверка ошибки авторизации"):
            assert response.status_code == 401
            assert response.json() == {'success': False, 'message': 'email or password are incorrect'}

        with allure.step("Логин и удаление пользователя"):
            login_delete_user(random_user_payload_for_create)