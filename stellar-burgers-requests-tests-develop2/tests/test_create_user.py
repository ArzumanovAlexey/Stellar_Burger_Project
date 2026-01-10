import allure


class TestCreateUser:
    @allure.feature('Создание пользователя')
    @allure.story('Успешное создание пользователя')
    @allure.severity(allure.severity_level.CRITICAL)
    def test_create_user_success(self, create_user_api, random_user_payload_for_create, login_delete_user):
        with allure.step("Создание пользователя"):
            response = create_user_api.create_user(random_user_payload_for_create)

        with allure.step("Проверка успешного создания"):
            assert response.status_code == 200
            assert response.json()['user']['email'] == random_user_payload_for_create['email']
            assert response.json()['user']['name'] == random_user_payload_for_create['name']

        with allure.step("Логин и удаление пользователя"):
            login_delete_user(random_user_payload_for_create)

    @allure.feature('Создание пользователя')
    @allure.story('Ошибка при создании дубликата пользователя')
    @allure.severity(allure.severity_level.NORMAL)
    def test_create_user_duplicate_error(self, create_user_api, random_user_payload_for_create, login_delete_user):
        with allure.step("Создание первого пользователя"):
            create_user_api.create_user(random_user_payload_for_create)

        with allure.step("Попытка создания дубликата пользователя"):
            response = create_user_api.create_user(random_user_payload_for_create)

        with allure.step("Проверка ошибки дубликата"):
            assert response.status_code == 403
            assert response.json() == {'success': False, 'message': 'User already exists'}

        with allure.step("Логин и удаление пользователя"):
            login_delete_user(random_user_payload_for_create)

    @allure.feature('Создание пользователя')
    @allure.story('Ошибка при создании пользователя без обязательных полей')
    @allure.severity(allure.severity_level.NORMAL)
    def test_create_user_no_required_field_error(self, create_user_api, random_user_payload_for_create):
        with allure.step("Попытка создания пользователя без пароля"):
            response = create_user_api.create_user(payload={
                "email": random_user_payload_for_create['email'],
                "name": random_user_payload_for_create['name']
            })

        with allure.step("Проверка ошибки обязательных полей"):
            assert response.status_code == 403
            assert response.json() == {'success': False, 'message': 'Email, password and name are required fields'}